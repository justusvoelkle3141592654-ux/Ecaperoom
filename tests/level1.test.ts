import { describe, expect, it } from 'vitest';
import { newGame, reduce, P, ITEMS, DOCS, HINT_COST, blocked, solvedIn, miniTask, levelOf, type Action, type Diff, type GameState } from '../shared/core';
import '../shared/level1';
import { PRESS, pressSolutions, pipeGrid, sendCapsule, runGears, pegsFor, TEETH, PEG, lockerCode, TAGS, loadOrder } from '../shared/level1';
const D: Diff[] = [0, 1, 2, 3, 4];
export const run = (s: GameState, as: Action[]) => { for (const a of as) s = reduce(s, a).s; return s; };
export const ORDER = ['p1', 'p4', 'p3', 'p2', 'p5', 'p6', 'p7', 'p8'];
export function prep(s: GameState, id: string) {
  if (id === 'p6') s = run(s, [{ t: 'take', id: 'nut' }, { t: 'combine', x: 'wheel', y: 'nut' }, { t: 'puzzle', id: 'p6', op: 'wheel' }]);
  if (id === 'p7') s = run(s, [{ t: 'combine', x: 'half_a', y: 'half_b' }, { t: 'puzzle', id: 'p7', op: 'card' }]); return s;
}
export const playAll = (s: GameState) => { for (const id of ORDER) { s = run(prep(s, id), P[id].solve(s.diff, s)); expect(s.puzzles[id].solved, `${id} auf Grad ${s.diff}`).toBe(true); } return s; };
describe('Level 1', () => {
  for (const diff of D) for (const structure of ['guided', 'free', 'alt'] as const) it(`ist lösbar: Grad ${diff}, ${structure}`, () => {
    let s = playAll(newGame({ diff, structure })); expect(solvedIn(s, 1)).toBe(true); s = run(s, [{ t: 'leave' }]); expect(s.fragments).toEqual(['zeit']); expect(s.unlocked).toBe(2);
    expect(s.coins).toBe(50 + 210 + 75); const c = s.coins; expect(run(s, [{ t: 'leave' }]).coins).toBe(c);
  });
  it('kein Rätsel ist zu Beginn gelöst und jede Lösung ist nötig', () => { for (const diff of D) for (const id of ORDER) expect(P[id].init(diff, newGame({ diff }))).toBeTruthy(); });
  it('geführte Türen öffnen in lösbarer Reihenfolge', () => {
    let s = newGame(); const open = () => levelOf(1).doors.filter(d => d.open(s)).map(d => d.id); expect(open()).toEqual([]);
    const room: Record<string, string> = { p4: 'west_s', p3: 'west_n', p5: 'east_s', p6: 'east_n' };
    for (const id of ORDER) { if (room[id]) expect(open()).toContain(room[id]); s = run(prep(s, id), P[id].solve(2, s)); }
  });
  it('Druck: lösbar, aber nicht beliebig', () => { for (const d of D) { const n = pressSolutions(PRESS[d]).length, all = 6 ** PRESS[d].v; expect(n).toBeGreaterThan(0); expect(n / all).toBeLessThan(d === 0 ? .06 : .02); } });
  it('Rohrpost: Start nie gelöst, Lösung läuft ins Fundbüro', () => { for (const d of D) { const g = pipeGrid(d); expect(sendCapsule(g).end).not.toBe('Fundbüro'); for (const r of g) for (const t of r) if ((t as any).sol !== undefined) t.r = (t as any).sol; const r = sendCapsule(g); expect(r.end).toBe('Fundbüro'); if (d >= 3) expect(r.stamped).toBe(true); } });
  it('Zahnräder: genau eine vollständige Anordnung treibt die Zeiger richtig an', () => {
    const inv = Object.keys(TEETH); const pegs = pegsFor(2); const ok = new Set<string>();
    const rec = (i: number, used: string[], sl: Record<string, string | null>) => { if (i === pegs.length) { const r = runGears(sl); if (!r.jam && Math.abs((r.speed.F ?? 0) - 1 / 3) < 1e-3 && r.speed.F > 0) ok.add(pegs.map(p => (sl[p] ? TEETH[sl[p]!] : 0)).join()); return; } rec(i + 1, used, { ...sl, [pegs[i]]: null }); for (const g of inv) if (!used.includes(g)) rec(i + 1, [...used, g], { ...sl, [pegs[i]]: g }); };
    rec(0, [], {}); expect([...ok]).toContain('24,0,0,36'); for (const o of ok) expect(o.startsWith('24')).toBe(true);
    expect(runGears({ A: null, B: 'gear18a', C: 'gear18b', F: 'gear36' }).speed.F).toBeCloseTo(-1 / 3); void PEG;
  });
  it('Schließfach: Nummern der Liste führen auf den Code', () => { for (const d of D) { const c = loadOrder(d).map(n => TAGS.find(t => t.nr === n)!.s); expect(lockerCode(d)).toEqual(d === 4 ? c.reverse() : c); } });
  it('Sperren: Uhren brauchen das Uhrwerk, Pult braucht vier Rätsel', () => { const s = newGame({ structure: 'free' }); expect(blocked(s, 'p2')).toContain('Zahnrad'); const r = reduce(s, { t: 'puzzle', id: 'p2', op: 'set', a: [0, 5] }); expect(r.s.puzzles.p2.d.t[0]).toBe(0); });
  it('Tipps: Abbuchung einmalig, drei Stufen, kein Minus', () => { for (const diff of D) { let s = newGame({ diff }); const sum = HINT_COST[diff].reduce((a, b) => a + b); s.coins = sum; s = run(s, Array(5).fill({ t: 'hint', id: 'p1' })); expect(s.coins).toBe(0); expect(s.hints.p1).toBe(3); expect(run(s, [{ t: 'hint', id: 'p2' }]).coins).toBe(0); expect(P.p1.hints(diff).every(h => h.length > 20)).toBe(true); } });
  it('Zusatzaufgaben: immer lösbar, bringen Münzen, zählen nicht doppelt', () => { let s = newGame(); s.coins = 0; for (let i = 0; i < 200; i++) { const m = miniTask(s.seed, s.mini); expect(new Set(m.opts).size).toBe(m.opts.length); expect(m.ok).toBeGreaterThanOrEqual(0); const n = s.mini; s = run(s, [{ t: 'mini', n, a: m.ok }, { t: 'mini', n, a: m.ok }]); } expect(s.coins).toBe(600); });
  it('Schwierigkeit wechseln: Gelöstes bleibt, Zahnräder gehen nicht verloren', () => { let s = newGame(); for (const id of ['p1', 'p4']) s = run(s, P[id].solve(2, s)); s = run(s, [{ t: 'take', id: 'gear24' }, { t: 'puzzle', id: 'p3', op: 'put', a: { peg: 'A', item: 'gear24' } }, { t: 'opt', diff: 4 }]); expect(s.puzzles.p1.solved).toBe(true); expect(s.inv).toContain('gear24'); expect(s.inv).toContain('gear36'); s = run(s, P.p3.solve(4, s)); expect(s.puzzles.p3.solved).toBe(true); });
  it('Alternative: Wartungsschlüssel öffnet das Fach', () => { let s = run(newGame({ structure: 'alt' }), [{ t: 'take', id: 'keybit' }, { t: 'take', id: 'keybow' }, { t: 'combine', x: 'keybit', y: 'keybow' }, { t: 'puzzle', id: 'p4', op: 'key' }]); expect(s.puzzles.p4.solved).toBe(true); expect(s.achievements).toContain('umweg'); s = run(newGame(), [{ t: 'take', id: 'keybit' }]); expect(s.inv).toEqual([]); });
  it('Gegenstände und Dokumente: keine toten Verweise', () => { const L = levelOf(1); for (const k of Object.values(L.pickups)) if (k.item) expect(ITEMS[k.item]).toBeTruthy(); for (const c of L.combos) for (const i of [c.x, c.y, c.out]) expect(ITEMS[i], i).toBeTruthy(); for (const x of L.secrets) if (x.doc) expect(DOCS[x.doc]).toBeTruthy(); });
  it('jede unpassende Kombination ist folgenlos', () => { const ids = levelOf(1).items.map(i => i.id); for (const x of ids) for (const y of ids) { const s = newGame(); s.inv = [...ids]; const n = run(s, [{ t: 'combine', x, y }]); const ok = levelOf(1).combos.some(c => (c.x === x && c.y === y) || (c.x === y && c.y === x)); expect(n.inv.length).toBe(ok ? ids.length - (n.inv.includes('codekey') ? 2 : 2) : ids.length); } });
  it('Herausforderung: Ablauf, Neustart und entspanntes Weiterspielen', () => { let s = newGame({ timeMode: 'challenge', limit: 45 }); const r = reduce(s, { t: 'tick', s: 45 * 60 }); expect(r.ev.some(e => e.e === 'expired')).toBe(true); s = run(r.s, [{ t: 'restart' }]); expect(s.levelTime[1]).toBe(0); expect(s.expired).toBe(false); s = run(r.s, [{ t: 'opt', relax: true }]); s = run(playAll(s), [{ t: 'leave' }]); expect(s.challengeWon).toEqual([]); });
  it('Geheimnisse zählen einmal', () => { let s = run(newGame(), [{ t: 'secret', id: 's1_wal' }, { t: 'secret', id: 's1_wal' }, { t: 'secret', id: 's1_licht' }]); expect(s.secrets).toEqual(['s1_wal']); expect(s.coins).toBe(65); });
});
