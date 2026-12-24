/** ABYSSIA – Spielkern: reine, deterministische Zustandslogik. Läuft unverändert im Browser und auf dem Server. */
import { teamaufgabe } from './team';
export type Diff = 0 | 1 | 2 | 3 | 4;
export type Structure = 'guided' | 'free' | 'alt';
export type TimeMode = 'relaxed' | 'stopwatch' | 'challenge';
export const DIFFS = ['Entdecker', 'Anfänger', 'Normal', 'Experte', 'Meister'] as const;
export const HINT_COST: number[][] = [[2, 4, 8], [3, 7, 14], [5, 10, 20], [6, 12, 25], [8, 16, 32]];
export const TIME_LIMITS = [45, 60, 75];

export interface PuzzleState { solved: boolean; d: any; diff: Diff; tries: number; via?: string }
export interface GameState {
  v: number; seed: number; level: number; unlocked: number; diff: Diff; structure: Structure; timeMode: TimeMode; limit: number;
  elapsed: number; levelTime: Record<number, number>; expired: boolean; challengeWon: number[];
  coins: number; coinsEarned: number; coinsSpent: number; puzzles: Record<string, PuzzleState>;
  inv: string[]; archive: string[]; taken: string[]; docs: string[]; hints: Record<string, number>; secrets: string[];
  flags: Record<string, any>; decisions: Record<string, string>; fragments: string[]; notes: string; achievements: string[];
  mini: number; miniOk: number; team: number; teamOk: number; levelsDone: number[]; coop: boolean; endings: string[]; rev: number;
}
export type Action =
  | { t: 'puzzle'; id: string; op: string; a?: any }
  | { t: 'take'; id: string } | { t: 'read'; id: string } | { t: 'secret'; id: string }
  | { t: 'combine'; x: string; y: string } | { t: 'hint'; id: string }
  | { t: 'mini'; n: number; a: number } | { t: 'team'; n: number; a: number[] } | { t: 'choice'; id: string; v: string }
  | { t: 'opt'; diff?: Diff; structure?: Structure; relax?: boolean }
  | { t: 'notes'; text: string } | { t: 'tick'; s: number } | { t: 'flag'; k: string }
  | { t: 'leave' } | { t: 'ende'; v: string } | { t: 'level'; n: number } | { t: 'restart' };
export interface Ev { e: string; id?: string; text?: string; n?: number; x?: any; who?: string }
export interface Control { id: string; label: string; value?: string; buttons: { label: string; op: string; a?: any; off?: boolean }[] }
export interface Ctx { s: GameState; ev: Ev[]; say(t: string): void; sfx(n: string): void; give(i: string): void; doc(i: string): void; has(i: string): boolean; drop(i: string): void }
export interface PuzzleDef {
  id: string; level: number; name: string; place: string; view: string; coins: number;
  goal: string; learn: string; needs: string[]; needItems?: string[];
  init(diff: Diff, s: GameState): any;
  op(d: any, op: string, a: any, c: Ctx, diff: Diff): boolean | void;   // true = gelöst
  onSolve?(c: Ctx, d: any, diff: Diff): void;
  onReset?(d: any, c: Ctx): void;
  controls(d: any, diff: Diff, s: GameState): Control[];
  status?(d: any, diff: Diff, s: GameState): string;
  hints(diff: Diff): [string, string, string];
  solve(diff: Diff, s: GameState): Action[];
  spec: { clues: string; solution: string; why: string; alt: string; errors: string; access: string; coop: string; save: string };
}
export interface ItemDef { id: string; name: string; text: string; model?: string; scale?: number; detail?: string; level: number }
export interface DocDef { id: string; level: number; kind: 'brief' | 'tagebuch' | 'technik' | 'foto' | 'audio' | 'zettel' | 'plan'; title: string; by?: string; date?: string; text: string | ((d: Diff) => string); hand?: 'antik' | 'schreib' | 'maschine'; draw?: string; voice?: string }
export interface Combo { x: string; y: string; out: string; text: string; if?: (s: GameState) => boolean }
export interface SecretDef { id: string; level: number; name: string; where: string; text: string; give?: string[]; doc?: string; needs?: (s: GameState) => string | null }
export interface LevelDef {
  n: number; key: string; name: string; sub: string; intro: string[]; outro: string[]; fragment: string; goal: string;
  puzzles: PuzzleDef[]; items: ItemDef[]; docs: DocDef[]; combos: Combo[]; secrets: SecretDef[];
  pickups: Record<string, { item?: string; doc?: string; cond?: (s: GameState) => boolean; text?: string }>;
  doors: { id: string; name: string; open: (s: GameState) => boolean; why: string }[];
  objective(s: GameState): string;
  voice?: Record<string, string>; choice?: { after: string; id: string; q: string; opts: { v: string; label: string; re: string }[] }; music?: string; rooms?: Record<string, string>;
}
export const LEVELS: LevelDef[] = [];
export const P: Record<string, PuzzleDef> = {}; export const ITEMS: Record<string, ItemDef> = {}; export const DOCS: Record<string, DocDef> = {}; export const SECRETS: Record<string, SecretDef> = {};
const COMBOS: Combo[] = [];
export function register(l: LevelDef) {
  LEVELS.push(l); LEVELS.sort((a, b) => a.n - b.n);
  l.puzzles.forEach(p => (P[p.id] = p)); l.items.forEach(i => (ITEMS[i.id] = i)); l.docs.forEach(d => (DOCS[d.id] = d)); l.secrets.forEach(x => (SECRETS[x.id] = x)); COMBOS.push(...l.combos);
}
export const levelOf = (n: number) => LEVELS.find(l => l.n === n)!;
export function rng(seed: number) { let a = seed >>> 0; return () => { a = (a + 0x6d2b79f5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
export const mod = (a: number, n: number) => ((a % n) + n) % n;
export const docText = (d: DocDef, diff: Diff) => (typeof d.text === 'function' ? d.text(diff) : d.text);

export interface NewOpts { seed?: number; diff?: Diff; structure?: Structure; timeMode?: TimeMode; limit?: number; level?: number; coop?: boolean }
export function newGame(o: NewOpts = {}): GameState {
  const s: GameState = {
    v: 1, seed: o.seed ?? 1927, level: o.level ?? 1, unlocked: o.level ?? 1, diff: o.diff ?? 2, structure: o.structure ?? 'guided', timeMode: o.timeMode ?? 'relaxed', limit: (o.limit ?? 60) * 60,
    elapsed: 0, levelTime: {}, expired: false, challengeWon: [], coins: 50, coinsEarned: 0, coinsSpent: 0, puzzles: {}, inv: [], archive: [], taken: [], docs: [], hints: {}, secrets: [],
    flags: {}, decisions: {}, fragments: [], notes: '', achievements: [], mini: 0, miniOk: 0, team: 0, teamOk: 0, levelsDone: [], coop: !!o.coop, endings: [], rev: 0,
  };
  enter(s, s.level); return s;
}
function enter(s: GameState, n: number) { for (const p of levelOf(n)?.puzzles ?? []) if (!s.puzzles[p.id]) s.puzzles[p.id] = { solved: false, d: p.init(s.diff, s), diff: s.diff, tries: 0 }; if (n === 5 && DOCS.zeichenschluessel && !s.docs.includes('zeichenschluessel')) s.docs.push('zeichenschluessel'); } // Finale auch ohne Level 1 lösbar
/** Fehlende Voraussetzung als Klartext oder null. */
export function blocked(s: GameState, id: string): string | null {
  const p = P[id]; const m = p.needs.filter(n => !s.puzzles[n]?.solved);
  return m.length ? `Zuerst fehlt noch: ${m.map(x => P[x].name).join(', ')}.` : null;
}
export const solvedIn = (s: GameState, n: number) => levelOf(n).puzzles.every(p => s.puzzles[p.id]?.solved);

/** Wendet eine Aktion an. Gibt einen neuen Zustand zurück; der alte bleibt unverändert. */
export function reduce(old: GameState, a: Action): { s: GameState; ev: Ev[] } {
  if (a.t === 'tick') { // häufig, daher ohne tiefe Kopie
    const s = { ...old, elapsed: old.elapsed + a.s, levelTime: { ...old.levelTime, [old.level]: (old.levelTime[old.level] ?? 0) + a.s } }; const ev: Ev[] = [];
    if (s.timeMode === 'challenge' && !s.expired && !s.levelsDone.includes(s.level)) {
      const left = s.limit - s.levelTime[s.level], was = left + a.s;
      for (const w of [600, 300, 60]) if (was > w && left <= w) ev.push({ e: 'msg', text: `Noch ${w / 60} Minute${w > 60 ? 'n' : ''}.` });
      if (left <= 0) { s.expired = true; ev.push({ e: 'expired' }); }
    }
    return { s, ev };
  }
  const s: GameState = structuredClone(old); const ev: Ev[] = []; s.rev++;
  const L = levelOf(s.level);
  const coins = (n: number) => { s.coins += n; s.coinsEarned += n; ev.push({ e: 'coins', n }); };
  const c: Ctx = {
    s, ev, say: t => void ev.push({ e: 'msg', text: t }), sfx: n => void ev.push({ e: 'sfx', id: n }), has: i => s.inv.includes(i),
    give: i => { if (!s.inv.includes(i) && !s.archive.includes(i)) { s.inv.push(i); ev.push({ e: 'item', id: i }); } },
    drop: i => { const k = s.inv.indexOf(i); if (k >= 0) { s.inv.splice(k, 1); if (!s.archive.includes(i)) s.archive.push(i); } },
    doc: i => { if (!s.docs.includes(i)) { s.docs.push(i); ev.push({ e: 'doc', id: i }); } },
  };
  switch (a.t) {
    case 'puzzle': {
      const p = P[a.id], q = s.puzzles[a.id]; if (!p || !q || p.level !== s.level) break;
      if (q.solved) break;
      const b = blocked(s, a.id); if (b) { c.say(b); c.sfx('deny'); break; }
      const done = p.op(q.d, a.op, a.a, c, q.diff); q.tries++;
      if (done) { q.solved = true; ev.push({ e: 'solved', id: p.id }); coins(p.coins); p.onSolve?.(c, q.d, q.diff); if (solvedIn(s, s.level)) ev.push({ e: 'ready' }); }
      break;
    }
    case 'take': {
      const k = L.pickups[a.id]; if (!k || s.taken.includes(a.id)) break;
      if (k.cond && !k.cond(s)) { c.say(k.text ?? 'Das geht noch nicht.'); break; }
      if (k.item) { s.taken.push(a.id); c.give(k.item); c.sfx('take'); }
      if (k.doc) c.doc(k.doc);
      break;
    }
    case 'read': if (DOCS[a.id]?.level === s.level) c.doc(a.id); break;
    case 'secret': {
      const x = SECRETS[a.id]; if (!x || x.level !== s.level || s.secrets.includes(a.id)) break;
      const m = x.needs?.(s); if (m) { c.say(m); break; }
      s.secrets.push(a.id); ev.push({ e: 'secret', id: a.id }); coins(15); x.give?.forEach(c.give); if (x.doc) c.doc(x.doc); break;
    }
    case 'combine': {
      if (!c.has(a.x) || !c.has(a.y) || a.x === a.y) break;
      const k = COMBOS.find(k => ((k.x === a.x && k.y === a.y) || (k.x === a.y && k.y === a.x)) && (!k.if || k.if(s)));
      if (!k) { c.say(`${ITEMS[a.x].name} und ${ITEMS[a.y].name} passen nicht zusammen.`); c.sfx('deny'); s.flags.badCombos = (s.flags.badCombos ?? 0) + 1; break; }
      c.drop(k.x); c.drop(k.y); c.give(k.out); c.say(k.text); c.sfx('combine'); s.flags.combined = (s.flags.combined ?? 0) + 1; break;
    }
    case 'hint': {
      const h = s.hints[a.id] ?? 0; if (!P[a.id] || h >= 3 || !s.puzzles[a.id]) break;
      const cost = HINT_COST[s.diff][h]; if (s.coins < cost) { ev.push({ e: 'poor', n: cost }); break; }
      s.coins -= cost; s.coinsSpent += cost; s.hints[a.id] = h + 1; ev.push({ e: 'hint', id: a.id, n: h + 1 }); break;
    }
    case 'team': {
      if (a.n !== s.team || !Array.isArray(a.a) || a.a.length > 40) break; const m = teamaufgabe(s.seed, s.team, s.diff);
      if (m.pruef(a.a)) { s.team++; s.teamOk++; coins(10); ev.push({ e: 'team', n: 1 }); } else ev.push({ e: 'team', n: 0 }); break;
    }
    case 'mini': {
      if (a.n !== s.mini) break; const m = miniTask(s.seed, s.mini); s.mini++;
      if (m.ok === a.a) { s.miniOk++; coins(3); ev.push({ e: 'mini', n: 1 }); } else ev.push({ e: 'mini', n: 0, text: m.why }); break;
    }
    case 'choice': if (!s.decisions[a.id]) { s.decisions[a.id] = a.v; ev.push({ e: 'choice', id: a.id, text: a.v }); } break;
    case 'opt':
      if (a.structure) s.structure = a.structure;
      if (a.relax) s.timeMode = 'relaxed';
      if (a.diff !== undefined && a.diff !== s.diff) {
        s.diff = a.diff; for (const [id, q] of Object.entries(s.puzzles)) if (!q.solved) { P[id].onReset?.(q.d, c); q.d = P[id].init(a.diff, s); q.diff = a.diff; }
        ev.push({ e: 'diff' });
      } break;
    case 'notes': s.notes = String(a.text).slice(0, 8000); break;
    case 'flag': if (/^[a-z_0-9]{1,30}$/.test(a.k)) s.flags[a.k] = true; break;
    case 'leave':
      if (!solvedIn(s, s.level) || s.levelsDone.includes(s.level)) break;
      s.levelsDone.push(s.level); s.fragments.push(L.fragment); s.unlocked = Math.max(s.unlocked, s.level + 1); coins(75);
      if (s.timeMode === 'challenge' && !s.expired) s.challengeWon.push(s.level);
      ev.push({ e: 'levelDone', n: s.level }); break;
    case 'ende': { // Entscheidung am Kern; darf später anders getroffen werden
      if (s.level !== 5 || !s.puzzles.h8?.solved || !/^[ABCD]$/.test(a.v) || (a.v === 'D' && s.secrets.length < 12)) break;
      s.endings.push(a.v); s.decisions.ende = a.v;
      if (!s.levelsDone.includes(5)) { s.levelsDone.push(5); s.fragments.push(L.fragment); coins(75); if (s.timeMode === 'challenge' && !s.expired) s.challengeWon.push(5); }
      ev.push({ e: 'ende', text: a.v }); break;
    }
    case 'level': if (a.n <= s.unlocked && levelOf(a.n)) { s.level = a.n; enter(s, a.n); s.expired = false; ev.push({ e: 'enter', n: a.n }); } break;
    case 'restart': { // Herausforderung: Level neu beginnen, Münzen und Tipps bleiben wie zu Levelbeginn
      for (const p of L.puzzles) { delete s.puzzles[p.id]; delete s.hints[p.id]; }
      const mine = new Set(L.items.map(i => i.id)), pk = new Set(Object.keys(L.pickups)); s.inv = s.inv.filter(i => !mine.has(i)); s.archive = s.archive.filter(i => !mine.has(i)); s.taken = s.taken.filter(i => !pk.has(i));
      s.coins = Math.min(s.coins, 50); s.levelTime[s.level] = 0; s.expired = false; enter(s, s.level); ev.push({ e: 'enter', n: s.level }); break;
    }
  }
  for (const x of checkAchievements(s)) ev.push({ e: 'ach', id: x });
  return { s, ev };
}

// ------------------------------------------------------------------ Zusatzaufgaben
const SIGNS: [string, string][] = [['···', 'Wir suchen'], ['— —', 'eine Antwort'], ['· —', 'Ich höre'], ['— · —', 'Ich komme'], ['— ·', 'Bitte warten'], ['····', 'Gute Nacht']];
export function miniTask(seed: number, n: number): { q: string; opts: string[]; ok: number; why: string } {
  const r = rng(seed * 7919 + n * 104729); const R = (a: number, b: number) => a + Math.floor(r() * (b - a + 1)); let q = '', good = '', bad: string[] = [], why = '';
  switch (R(0, 3)) {
    case 0: { const a = R(2, 9), d = R(2, 6), k = R(0, 1); const f = (i: number) => (k ? a + d * i + i * (i - 1) / 2 : a + d * i); q = `Zahnradfolge aus der Werkstatt: ${[0, 1, 2, 3].map(f).join(' – ')} – ?`; good = String(f(4)); bad = [f(4) + 1, f(4) - 1, f(4) + d + 1].map(String); why = k ? 'Der Abstand wächst jedes Mal um eins.' : `Es kommen jedes Mal ${d} dazu.`; break; }
    case 1: { const g = R(3, 6); const cw = g % 2 === 1; q = `${g} Zahnräder greifen in einer Reihe ineinander. Das erste dreht sich rechtsherum. Wie dreht sich das letzte?`; good = cw ? 'rechtsherum' : 'linksherum'; bad = [cw ? 'linksherum' : 'rechtsherum', 'gar nicht']; why = 'Von Rad zu Rad kehrt sich die Richtung um.'; break; }
    case 2: { const h = R(1, 9), m = R(1, 9) * 5, d = R(3, 13) * 5; const e = h * 60 + m + d; const f = (t: number) => `${Math.floor(t / 60)}:${String(t % 60).padStart(2, '0')}`; q = `Ein Zug fährt um ${f(h * 60 + m)} Uhr ab und braucht ${d} Minuten. Wann kommt er an?`; good = f(e); bad = [f(e + 10), f(e - 5), f(e + 60)]; why = `${f(h * 60 + m)} Uhr plus ${d} Minuten ergibt ${f(e)} Uhr.`; break; }
    default: { const k = [0, 1, 2, 3].sort(() => r() - .5); const a = R(2, 5), b = R(1, 4); q = `Zwei Ventile füllen einen Kessel mit ${a} und ${b} Litern je Minute, ein Abfluss nimmt ${1} Liter. Wie viel ist nach ${k[0] + 3} Minuten im Kessel?`; const v = (a + b - 1) * (k[0] + 3); good = `${v} Liter`; bad = [`${v + k[0] + 3} Liter`, `${v + 2} Liter`, `${v - 1} Liter`]; why = `Je Minute bleiben ${a + b - 1} Liter übrig.`; }
  }
  const opts = [good, ...new Set(bad.filter(b => b !== good))]; for (let i = opts.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [opts[i], opts[j]] = [opts[j], opts[i]]; }
  return { q, opts, ok: opts.indexOf(good), why };
}
export { SIGNS };

// ------------------------------------------------------------------ Erfolge
export interface Ach { id: string; name: string; text: string; ok: (s: GameState) => boolean }
const solved = (s: GameState) => Object.values(s.puzzles).filter(p => p.solved).length;
const lvl = (s: GameState, n: number) => s.levelsDone.includes(n);
export const ACHIEVEMENTS: Ach[] = [
  { id: 'erstes_licht', name: 'Das erste Licht', text: 'Löse dein erstes Rätsel.', ok: s => solved(s) >= 1 },
  { id: 'willkommen', name: 'Willkommen in Abyssia', text: 'Schließe die Empfangshalle ab.', ok: s => lvl(s, 1) },
  { id: 'mechanik', name: 'Meister der Mechanik', text: 'Setze das Uhrwerk mit höchstens drei Probeläufen instand.', ok: s => !!s.puzzles.p3?.solved && (s.puzzles.p3.d.runs ?? 9) <= 3 },
  { id: 'botanik', name: 'Botanisches Genie', text: 'Schließe die Gärten des ewigen Lichts ab.', ok: s => lvl(s, 2) },
  { id: 'dirigent', name: 'Dirigent der Tiefe', text: 'Schließe das Konzert der Tiefsee ab.', ok: s => lvl(s, 3) },
  { id: 'spiegel', name: 'Jenseits des Spiegels', text: 'Schließe das Observatorium ab.', ok: s => lvl(s, 4) },
  { id: 'herz', name: 'Das Herz schlägt', text: 'Schließe das Herz von Abyssia ab.', ok: s => lvl(s, 5) },
  { id: 'archivar', name: 'Archivar', text: 'Finde 12 Schriftstücke.', ok: s => s.docs.length >= 12 },
  { id: 'archivar2', name: 'Oberarchivarin', text: 'Finde 40 Schriftstücke.', ok: s => s.docs.length >= 40 },
  { id: 'muenzen', name: 'Münzsammler', text: 'Verdiene insgesamt 200 Münzen.', ok: s => s.coinsEarned >= 200 },
  { id: 'muenzen2', name: 'Schatzmeister', text: 'Verdiene insgesamt 800 Münzen.', ok: s => s.coinsEarned >= 800 },
  { id: 'ohne_tipp', name: 'Ohne einen einzigen Tipp', text: 'Schließe ein Level ohne Tipp ab.', ok: s => s.levelsDone.some(n => levelOf(n).puzzles.every(p => !s.hints[p.id])) },
  { id: 'gemeinsam', name: 'Gemeinsam unter Wasser', text: 'Löst im Online-Modus ein Rätsel.', ok: s => s.coop && solved(s) >= 1 },
  { id: 'gemeinsam2', name: 'Eingespielte Mannschaft', text: 'Schließt im Online-Modus ein Level ab.', ok: s => s.coop && s.levelsDone.length >= 1 },
  { id: 'fuenf_welten', name: 'Meister aller fünf Welten', text: 'Schließe alle fünf Level ab.', ok: s => s.levelsDone.length >= 5 },
  { id: 'harmonie', name: 'Die vollkommene Harmonie', text: 'Erreiche das besondere vierte Ende.', ok: s => s.endings.includes('D') },
  { id: 'enden', name: 'Alle Wege gesehen', text: 'Erlebe alle vier Enden.', ok: s => new Set(s.endings).size >= 4 },
  { id: 'geheimnis', name: 'Hinter der Fassade', text: 'Entdecke dein erstes Geheimnis.', ok: s => s.secrets.length >= 1 },
  { id: 'geheimnis3', name: 'Nichts bleibt verborgen', text: 'Entdecke alle drei Geheimnisse eines Levels.', ok: s => LEVELS.some(l => l.secrets.length >= 3 && l.secrets.every(x => s.secrets.includes(x.id))) },
  { id: 'geheimnis15', name: 'Stimme der Gründerin', text: 'Entdecke 15 Geheimnisse.', ok: s => s.secrets.length >= 15 },
  { id: 'bastler', name: 'Aus zwei mach eins', text: 'Kombiniere zwei Gegenstände.', ok: s => (s.flags.combined ?? 0) >= 1 },
  { id: 'haelften', name: 'Zwei Hälften', text: 'Löse 5 Aufgaben mit geteilten Blättern.', ok: s => s.teamOk >= 5 },
  { id: 'rechner', name: 'Nachhilfe bei Herrn Brehm', text: 'Löse 10 Zusatzaufgaben.', ok: s => s.miniOk >= 10 },
  { id: 'uhr', name: 'Pünktlich wie die Station', text: 'Schließe ein Level im Herausforderungsmodus rechtzeitig ab.', ok: s => s.challengeWon.length >= 1 },
  { id: 'schnell', name: 'Der Mittagszug', text: 'Schließe ein Level in unter 25 Minuten ab.', ok: s => s.levelsDone.some(n => (s.levelTime[n] ?? 1e9) < 1500) },
  { id: 'experte', name: 'Tiefes Verständnis', text: 'Schließe ein Level als Experte oder Meister ab.', ok: s => s.levelsDone.some(n => levelOf(n).puzzles.every(p => (s.puzzles[p.id]?.diff ?? 0) >= 3)) },
  { id: 'umweg', name: 'Der andere Weg', text: 'Löse ein Rätsel auf einem alternativen Weg.', ok: s => Object.values(s.puzzles).some(p => p.solved && !!p.via) },
  { id: 'notiz', name: 'Eigene Handschrift', text: 'Schreibe eine persönliche Notiz ins Tagebuch.', ok: s => s.notes.trim().length >= 10 },
];
function checkAchievements(s: GameState): string[] { const n: string[] = []; for (const a of ACHIEVEMENTS) if (!s.achievements.includes(a.id) && a.ok(s)) { s.achievements.push(a.id); n.push(a.id); } return n; }
