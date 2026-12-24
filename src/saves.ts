import { merke, sichere } from './umgebung';
import { newGame, type GameState } from '../shared/core';
/** Spielstände in IndexedDB: jeder Platz hat eine Sicherung und eine Prüfsumme. */
export interface Save { id: string; name: string; when: number; kind: 'auto' | 'manuell' | 'entscheidung'; state: GameState; pos: { x: number; z: number; yaw: number }; sum: string }
export const SAVE_VERSION = 1; export const SLOTS = 6;
const sum = (s: GameState) => { const t = JSON.stringify(s); let a = 2166136261; for (let i = 0; i < t.length; i++) { a ^= t.charCodeAt(i); a = Math.imul(a, 16777619); } return (a >>> 0).toString(16) + '-' + t.length; };
let dbp: Promise<IDBDatabase> | null = null;
function db() { return (dbp ??= new Promise((ok, no) => { const r = indexedDB.open('abyssia', 1); r.onupgradeneeded = () => { r.result.createObjectStore('saves', { keyPath: 'id' }); r.result.createObjectStore('backup', { keyPath: 'id' }); }; r.onsuccess = () => ok(r.result); r.onerror = () => { dbp = null; no(r.error); }; })); }
const req = <T>(r: IDBRequest<T>) => new Promise<T>((ok, no) => { r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });
/** Ältere Stände ergänzen: fehlende Felder erhalten Vorgabewerte. */
export function migrate(s: any): GameState { if (!s || typeof s !== 'object' || typeof s.level !== 'number' || !s.puzzles) throw new Error('Das ist kein Abyssia-Spielstand.'); if ((s.v ?? 0) > SAVE_VERSION) throw new Error('Dieser Spielstand stammt aus einer neueren Fassung des Spiels.'); const base = newGame({ level: 1, diff: s.diff }); const out = { ...base, ...s, v: SAVE_VERSION }; for (const [k, v] of Object.entries(base.puzzles)) if (!out.puzzles[k]) out.puzzles[k] = v; return out; }
const valid = (x: Save | undefined): x is Save => { try { return !!x && sum(x.state) === x.sum; } catch { return false; } };
export async function writeSave(x: Omit<Save, 'sum' | 'when'>) { const d = await db(), t = d.transaction(['saves', 'backup'], 'readwrite'); const old = (await req(t.objectStore('saves').get(x.id))) as Save | undefined; if (valid(old)) t.objectStore('backup').put(old); t.objectStore('saves').put({ ...x, when: Date.now(), sum: sum(x.state) }); await new Promise<void>((ok, no) => { t.oncomplete = () => ok(); t.onerror = () => no(t.error); t.onabort = () => no(t.error); }); }
export async function readSave(id: string): Promise<{ save: Save; fromBackup: boolean } | null> { const d = await db(), t = d.transaction(['saves', 'backup']); const a = (await req(t.objectStore('saves').get(id))) as Save | undefined, b = (await req(t.objectStore('backup').get(id))) as Save | undefined; if (valid(a)) return { save: { ...a, state: migrate(a.state) }, fromBackup: false }; if (valid(b)) return { save: { ...b, state: migrate(b.state) }, fromBackup: true }; return null; }
/** Für die Liste: Ein beschädigter Eintrag wird durch seine Sicherung ersetzt oder ausgelassen und stört die übrigen nicht. */
export async function listSaves(): Promise<Save[]> { try { const d = await db(), t = d.transaction(['saves', 'backup']), a = req(t.objectStore('saves').getAll()) as Promise<Save[]>, b = req(t.objectStore('backup').getAll()) as Promise<Save[]>; const [l, r] = await Promise.all([a, b]); return l.map(x => (valid(x) ? x : r.find(y => y.id === (x as Save).id && valid(y)))).filter((x): x is Save => !!x && !!x.state?.puzzles).sort((x, y) => y.when - x.when); } catch { return []; } }
export async function deleteSave(id: string) { const d = await db(), t = d.transaction(['saves', 'backup'], 'readwrite'); t.objectStore('saves').delete(id); t.objectStore('backup').delete(id); await new Promise(ok => (t.oncomplete = ok)); }
export async function restoreBackup(id: string) { const d = await db(); const b = (await req(d.transaction('backup').objectStore('backup').get(id))) as Save | undefined; if (!valid(b)) return false; const t = d.transaction('saves', 'readwrite'); t.objectStore('saves').put(b); await new Promise(ok => (t.oncomplete = ok)); return true; }
export function exportSave(x: Save) { return sichere(`abyssia-${x.name.replace(/[^\wäöüß-]+/gi, '_')}.json`, JSON.stringify({ spiel: 'abyssia', ...x })); }
export async function importSave(f: File): Promise<Save> { const j = JSON.parse(await f.text()); if (j.spiel !== 'abyssia') throw new Error('Das ist kein Abyssia-Spielstand.'); if (sum(j.state) !== j.sum) throw new Error('Die Datei ist beschädigt oder wurde verändert.'); const x: Save = { id: 'import-' + Date.now(), name: String(j.name).slice(0, 40), kind: 'manuell', when: Date.now(), state: migrate(j.state), pos: j.pos, sum: '' }; await writeSave(x); return x; }
/** Profilweite Dinge, die unabhängig vom Spielstand bleiben. */
/** Bestzeit in Sekunden je „Level-Grad“, nur mit laufender Uhr und ohne überzogenes Zeitlimit. */
export interface Profile { achievements: string[]; endings: string[]; unlocked: number; best: Record<string, number> }
export const profile: Profile = (() => { try { return { achievements: [], endings: [], unlocked: 1, best: {}, ...JSON.parse(localStorage.getItem('abyssia.profile') ?? '{}') }; } catch { return { achievements: [], endings: [], unlocked: 1, best: {} }; } })();
export function syncProfile(s: GameState) { profile.achievements = [...new Set([...profile.achievements, ...s.achievements])]; profile.endings = [...new Set([...profile.endings, ...s.endings])]; profile.unlocked = Math.max(profile.unlocked, s.unlocked); merke('abyssia.profile', JSON.stringify(profile)); }
/** Trägt die Levelzeit ein. Ergebnis: neue Bestzeit, bisherige Bestzeit oder null, wenn nicht gewertet wird. */
export function bestzeit(s: GameState, n: number): { neu: boolean; alt?: number } | null {
  const t = Math.round(s.levelTime[n] ?? 0), k = `${n}-${s.diff}`; if (s.timeMode === 'relaxed' || s.expired || !t) return null; const alt = profile.best[k];
  if (alt && alt <= t) return { neu: false, alt }; profile.best[k] = t; merke('abyssia.profile', JSON.stringify(profile)); return { neu: true, alt };
}
