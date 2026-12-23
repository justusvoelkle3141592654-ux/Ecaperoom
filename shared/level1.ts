import { register, mod, rng, type PuzzleDef, type Diff, type GameState, type Ctx, type Action } from './core';
import { docs1, intro1, outro1, ARCHIV, CHOICE1 } from './content1';

// ---------------------------------------------------------------- gemeinsame Daten (auch für die 3D-Darstellung)
export const DEST = ['Werft', 'Gärten', 'Konzerthaus', 'Observatorium', 'Zentrum'] as const;
export const TRAVEL: Record<string, number> = { Werft: 15, Gärten: 50, Konzerthaus: 40, Observatorium: 65, Zentrum: 35 };
export const TABLE: Record<string, string[]> = { Werft: ['07:40', '16:30'], Gärten: ['09:20', '13:10', '17:45'], Konzerthaus: ['10:30', '19:40'], Observatorium: ['14:10', '21:05'], Zentrum: ['08:15', '11:50', '12:35†', '15:05', '18:20'] };
export const TIMES = ['08:15', '09:20', '11:50', '12:35', '14:10', '15:05', '18:20', '19:40'];
export const SYMB = ['Muschel', 'Anker', 'Stern', 'Lampe', 'Fisch', 'Welle', 'Note', 'Krone'] as const;
export const TAGS = [{ nr: 214, s: 1, o: 'H. Marwitz' }, { nr: 207, s: 2, o: 'H. Marwitz' }, { nr: 231, s: 5, o: 'E. Lindqvist' }, { nr: 219, s: 0, o: 'H. Marwitz' }, { nr: 222, s: 4, o: 'H. Marwitz' }, { nr: 240, s: 3, o: 'H. Marwitz' }, { nr: 203, s: 6, o: 'C. Voss' }];
const LOAD: Record<Diff, number[]> = { 0: [219, 207, 240], 1: [219, 207, 240, 214], 2: [219, 207, 240, 214], 3: [219, 207, 240, 214, 222], 4: [219, 207, 240, 214, 222] };
export const loadOrder = (d: Diff) => LOAD[d];
export const lockerCode = (d: Diff) => { const c = LOAD[d].map(n => TAGS.find(t => t.nr === n)!.s); return d === 4 ? c.reverse() : c; };
export const ticketRows = (d: Diff) => [1, 2, 3, 3, 4][d];
const T_ROWS = ['111', '010', '010', '111'];
export const ticketTime = (d: Diff) => (d >= 3 ? '15:05' : '12:35');
const hhmm = (t: number) => `${Math.floor(t / 60) || 12}:${String(t % 60).padStart(2, '0')}`;
export { hhmm };
export const CLOCKS = ['Empfang', 'Gärten', 'Konzerthaus', 'Observatorium'];
export const CLOCK_SOL = [225, 250, 210, 260]; // 3:45, 4:10, 3:30, 4:20

// ------------------------------------------------ Zahnradphysik (Einheit: Meter auf der Tafel, Modul .02)
export const TEETH: Record<string, number> = { gear18a: 18, gear18b: 18, gear24: 24, gear30: 30, gear36: 36 };
export const PEG: Record<string, [number, number]> = { D: [-.85, -.25], A: [-.538, -.07], B: [-.65, -.474], C: [-.311, -.352], F: [.05, .05], S: [.702, .15] };
export const pegsFor = (d: Diff) => (d === 0 ? ['A', 'F'] : d <= 2 ? ['A', 'B', 'C', 'F'] : ['A', 'B', 'C', 'F', 'S']);
export function runGears(slots: Record<string, string | null>): { jam: string | null; speed: Record<string, number> } {
  const g: { p: string; x: number; y: number; t: number }[] = [{ p: 'D', x: PEG.D[0], y: PEG.D[1], t: 12 }];
  for (const [p, i] of Object.entries(slots)) if (i) g.push({ p, x: PEG[p][0], y: PEG[p][1], t: TEETH[i] });
  const adj: [number, number][] = [];
  for (let i = 0; i < g.length; i++) for (let j = i + 1; j < g.length; j++) {
    const d = Math.hypot(g[i].x - g[j].x, g[i].y - g[j].y), r = (g[i].t + g[j].t) * .01;
    if (d < r - .012) return { jam: `${g[i].t} und ${g[j].t} Zähne`, speed: {} };
    if (Math.abs(d - r) <= .012) adj.push([i, j]);
  }
  const sp: (number | undefined)[] = []; sp[0] = 1; const q = [0];
  while (q.length) { const i = q.shift()!; for (const [a, b] of adj) { const j = a === i ? b : b === i ? a : -1; if (j < 0) continue; const v = -sp[i]! * g[i].t / g[j].t; if (sp[j] === undefined) { sp[j] = v; q.push(j); } else if (Math.abs(sp[j]! - v) > 1e-6) return { jam: 'ein geschlossener Kreis', speed: {} }; } }
  return { jam: null, speed: Object.fromEntries(g.map((x, i) => [x.p, sp[i] ?? 0])) };
}

// ------------------------------------------------ Rohrpost
export const DIRS = [[1, 0], [0, -1], [-1, 0], [0, 1]]; // 0 Ost, 1 Nord (nach oben, Zeile-1), 2 West, 3 Süd
export interface Tile { k: 'I' | 'L' | 'X'; r: number; lock?: boolean; stamp?: boolean }
export const POST_DST = ['Gärten', 'Fundbüro', 'Stationsleitung', 'Werft']; export const POST_COLS = 6, POST_ROWS = 4, POST_IN = 1, POST_OUT = 1;
/** Offene Seiten einer Fliese. L öffnet bei r=0 West+Nord; jede Drehung geht im Uhrzeigersinn. */
export const opens = (t: Tile) => (t.k === 'X' ? [] : (t.k === 'I' ? [0, 2] : [2, 1]).map(d => mod(d - t.r, 4)));
const PATHS: Record<Diff, [number, number][]> = {
  0: [[0, 1], [1, 1], [1, 2], [2, 2], [3, 2], [3, 1], [4, 1], [5, 1]],
  1: [[0, 1], [0, 0], [1, 0], [2, 0], [2, 1], [3, 1], [3, 2], [4, 2], [4, 1], [5, 1]],
  2: [[0, 1], [0, 2], [1, 2], [1, 1], [1, 0], [2, 0], [3, 0], [3, 1], [3, 2], [4, 2], [5, 2], [5, 1]],
  3: [[0, 1], [0, 2], [0, 3], [1, 3], [1, 2], [1, 1], [1, 0], [2, 0], [2, 1], [2, 2], [3, 2], [3, 3], [4, 3], [4, 2], [4, 1], [5, 1]],
  4: [[0, 1], [0, 0], [1, 0], [1, 1], [1, 2], [0, 2], [0, 3], [1, 3], [2, 3], [2, 2], [2, 1], [2, 0], [3, 0], [3, 1], [3, 2], [4, 2], [4, 1], [4, 0], [5, 0], [5, 1]],
};
export function pipeGrid(diff: Diff): Tile[][] {
  const R = rng(501 + diff * 17); const g: Tile[][] = Array.from({ length: POST_ROWS }, () => Array.from({ length: POST_COLS }, () => ({ k: R() < .55 ? 'L' : R() < .75 ? 'I' : 'X', r: Math.floor(R() * 4) } as Tile)));
  const p = PATHS[diff];
  p.forEach(([x, y], i) => {
    const a = i ? p[i - 1] : [-1, POST_IN], b = i < p.length - 1 ? p[i + 1] : [6, POST_OUT]; const side = (q: number[]) => DIRS.findIndex(d => d[0] === q[0] - x && d[1] === q[1] - y);
    const s1 = side(a), s2 = side(b), k = mod(s1 - s2, 4) === 2 ? 'I' : 'L'; let r = 0; const t: Tile = { k, r: 0 };
    for (r = 0; r < 4; r++) { t.r = r; const o = opens(t); if (o.includes(s1) && o.includes(s2)) break; }
    const lock = diff === 0 ? i % 2 === 0 : diff === 1 ? i % 3 === 0 : false; (t as any).sol = r;
    if (!lock) t.r = mod(r + 1 + Math.floor(R() * (k === 'I' ? 1 : 3)) , 4); if (k === 'I' && !lock && mod(t.r - r, 2) === 0) t.r = mod(t.r + 1, 4);
    if (lock) t.lock = true; g[y][x] = t;
  });
  if (diff >= 3) g[diff === 3 ? 3 : 3][diff === 3 ? 0 : 2].stamp = true;
  return g;
}
export function sendCapsule(g: Tile[][]): { path: [number, number][]; end: string; stamped: boolean } {
  let x = 0, y = POST_IN, from = 2; const path: [number, number][] = []; let stamped = false;
  for (let i = 0; i < 40; i++) {
    if (x === POST_COLS) return { path, end: POST_DST[y], stamped };
    if (x < 0 || y < 0 || y >= POST_ROWS) return { path, end: 'wand', stamped };
    const t = g[y][x], o = opens(t); if (!o.includes(from)) return { path, end: 'stau', stamped };
    path.push([x, y]); if (t.stamp) stamped = true; const out = o.find(d => d !== from)!; x += DIRS[out][0]; y += DIRS[out][1]; from = mod(out + 2, 4);
  }
  return { path, end: 'stau', stamped };
}

// ------------------------------------------------ Druck
export interface PressCfg { v: number; m: number[][]; band: [number, number][]; max?: number }
export const PRESS: Record<Diff, PressCfg> = {
  0: { v: 3, m: [[2, 1, 0], [0, 1, 2]], band: [[7, 8], [9, 10]] },
  1: { v: 4, m: [[2, 1, 0, 0], [0, 1, 2, 0], [0, 0, 1, 2]], band: [[7, 8], [9, 10], [6, 7]] },
  2: { v: 4, m: [[2, 1, 0, 0], [0, 1, 2, 0], [1, 0, 1, 2]], band: [[7, 7], [9, 9], [8, 9]] },
  3: { v: 5, m: [[2, 1, 0, 0, 0], [0, 1, 2, 0, -1], [1, 0, 1, 2, 0], [0, 0, 0, 1, 3]], band: [[7, 7], [8, 8], [9, 10], [5, 6]] },
  4: { v: 5, m: [[2, 1, 0, 0, 0], [0, 1, 2, 0, -1], [1, 0, 1, 2, 0], [0, 0, 0, 1, 3]], band: [[8, 8], [6, 6], [8, 8], [7, 8]], max: 11 },
};
export const gauges = (c: PressCfg, v: number[]) => c.m.map(r => r.reduce((a, k, i) => a + k * v[i], 0));
export const pressOk = (c: PressCfg, v: number[]) => gauges(c, v).every((g, i) => g >= c.band[i][0] && g <= c.band[i][1]) && (!c.max || v.reduce((a, b) => a + b, 0) <= c.max);
export function pressSolutions(c: PressCfg): number[][] { const out: number[][] = []; const rec = (v: number[]) => { if (v.length === c.v) { if (pressOk(c, v)) out.push(v); return; } for (let k = 0; k <= 5; k++) rec([...v, k]); }; rec([]); return out; }

// ------------------------------------------------ Licht
export const SIGN_TABLE: [string, string][] = [['sss', 'Wir suchen'], ['ll', 'eine Antwort'], ['sl', 'Ich höre'], ['lsl', 'Ich komme'], ['ls', 'Bitte warten'], ['ssss', 'Gute Nacht'], ['lll', 'Wer bist du?'], ['sls', 'Ein Freund']];
export const REPLY: Record<Diff, string> = { 0: 'sl', 1: 'sl lsl', 2: 'sl lsl', 3: 'sls sl lsl', 4: 'sls ls lsl' };
export const glyph = (s: string) => [...s].map(c => (c === 's' ? '●' : c === 'l' ? '▬' : '   ')).join(' ');
export const LEVERS = ['Uhr', 'Licht', 'Druck', 'Fahrt']; const LEVER_ORDER = [2, 1, 0, 3];
export const consoleTime = (d: Diff) => (d === 4 ? 260 : 225);

const act = (id: string, op: string, a?: any): Action => ({ t: 'puzzle', id, op, a });

const p1: PuzzleDef = {
  id: 'p1', level: 1, name: 'Der verstummte Fahrkartenautomat', place: 'Empfangshalle, Westseite', view: 'p1', coins: 10, needs: [],
  goal: 'Stelle eine gültige Fahrkarte aus.', learn: 'Aus Beispielen eine Regel ableiten: Was bedeutet jede Lochreihe?',
  init: d => ({ dest: 0, time: 0, holes: Array.from({ length: ticketRows(d) }, () => [0, 0, 0]) }),
  op(d, op, a, c, diff) {
    if (op === 'dest') { d.dest = mod(d.dest + (a < 0 ? -1 : 1), DEST.length); c.sfx('dial'); }
    if (op === 'time') { d.time = mod(d.time + (a < 0 ? -1 : 1), TIMES.length); c.sfx('dial'); }
    if (op === 'hole' && d.holes[a?.[0]]?.[a?.[1]] !== undefined) { d.holes[a[0]][a[1]] ^= 1; c.sfx('click'); }
    if (op === 'print') {
      c.sfx('lever'); const bad: string[] = [];
      if (DEST[d.dest] !== 'Zentrum') bad.push('Das Ziel entspricht nicht dem Auftrag in Herrn Brehms Brief.');
      else if (TIMES[d.time] !== ticketTime(diff)) bad.push(TABLE.Zentrum.some(t => t.startsWith(TIMES[d.time])) ? 'Dieser Zug fährt ins Zentrum, ist aber nicht der verlangte.' : 'Zu dieser Zeit fährt kein Zug ins Zentrum.');
      const w = d.holes.findIndex((h: number[], i: number) => h.join('') !== T_ROWS[i]);
      if (!bad.length && w >= 0) bad.push(diff <= 2 ? `Der Automat prüft die Lochung. Reihe ${w + 1} passt nicht zu dieser Fahrt.` : 'Die Lochung passt nicht zu dieser Fahrt.');
      if (bad.length) { c.say(bad[0]); c.sfx('deny'); return; }
      return true;
    }
  },
  onSolve(c) { c.give('ticket'); c.doc('ton_anton'); c.say('Der Automat ruckt, summt und schiebt eine Fahrkarte heraus. Nach hundert Jahren der erste Fahrgast.'); },
  controls: (d, diff) => [
    { id: 'dest', label: 'Fahrtziel', value: DEST[d.dest], buttons: [{ label: 'Zurück', op: 'dest', a: -1 }, { label: 'Weiter', op: 'dest', a: 1 }] },
    { id: 'time', label: 'Abfahrt', value: TIMES[d.time], buttons: [{ label: 'Früher', op: 'time', a: -1 }, { label: 'Später', op: 'time', a: 1 }] },
    ...d.holes.map((h: number[], r: number) => ({ id: 'r' + r, label: `Lochreihe ${r + 1}`, value: h.map(x => (x ? '●' : '○')).join(' '), buttons: h.map((_x, k) => ({ label: `Loch ${k + 1}`, op: 'hole', a: [r, k] })) })),
    { id: 'print', label: 'Hebel', buttons: [{ label: 'Fahrkarte ausgeben', op: 'print' }] },
  ],
  hints: d => [
    'Auf dem Sofa und in den Leseecken liegen alte Fahrkarten. Vergleiche, was gleich ist und was sich ändert, und lies Herrn Brehms Brief in der östlichen Leseecke.',
    ['Es gibt hier nur eine Lochreihe: Sie steht für das Fahrtziel. Der Aushang neben dem Automaten erklärt das Zentrum.', 'Reihe 1 steht für das Fahrtziel, Reihe 2 für die Tageszeit.', 'Reihe 1 steht für das Fahrtziel, Reihe 2 für die Tageszeit, Reihe 3 für die Fahrtart.', 'Reihe 1: Ziel, Reihe 2: Tageszeit, Reihe 3: Fahrtart. Achte bei der Zeit auf das kleine Kreuz auf der Anzeigetafel: Der Brief wurde für einen Sonntag geschrieben.', 'Reihe 1: Ziel, Reihe 2: Tageszeit, Reihe 3: Fahrtart. Die vierte Reihe ergänzt jede Spalte zu einer geraden Zahl von Löchern. Und: Es ist Sonntag.'][d],
    `Ziel: Zentrum. Abfahrt: ${ticketTime(d)} Uhr. Lochung von oben nach unten: ${T_ROWS.slice(0, ticketRows(d)).map(r => [...r].map(x => (x === '1' ? '●' : '○')).join('')).join(' / ')}. Dann den roten Hebel ziehen.`],
  solve: d => [...Array(4).fill(act('p1', 'dest', 1)), ...Array(TIMES.indexOf(ticketTime(d))).fill(act('p1', 'time', 1)), ...T_ROWS.slice(0, ticketRows(d)).flatMap((r, i) => [...r].flatMap((x, k) => (x === '1' ? [act('p1', 'hole', [i, k])] : []))), act('p1', 'print')],
  spec: { clues: 'Drei alte Fahrkarten (Leseecke Südwest, Halle vor den Bänken, Leseecke Nordost); Aushang am Automaten; Brief von Anton Brehm (Leseecke Südost); Anzeigetafel über der Westwand.', solution: 'Ziel Zentrum, Abfahrt 12:35 (ab Experte 15:05, weil der 12:35-Zug sonntags nicht fährt). Lochung 111 / 010 / 010 / 111, je nach Schwierigkeit die ersten 1, 2, 3, 3 oder 4 Reihen.', why: 'Die Karten unterscheiden sich in Ziel, Tageszeit und Fahrtart; je eine Lochreihe ändert sich mit. Das Zentrum trägt laut Aushang die Löcher aller Linien. Der Brief nennt die einfache Fahrt und den ersten Zug nach dem Mittagsläuten.', alt: 'Keine; die Lochung ist eindeutig.', errors: 'Falsches Ziel, falscher Zug, falsche Reihe: Der Automat nennt jeweils, was nicht passt. Kein Verlust.', access: 'Alle Knöpfe als Liste mit Textwerten; Löcher als ●/○ mit Nummern.', coop: 'Alle sehen dieselbe Einstellung; eine Person kann die Karten vorlesen, die andere stellt ein.', save: 'Ziel, Zeit und jedes Loch werden gespeichert.' },
};

const p4: PuzzleDef = {
  id: 'p4', level: 1, name: 'Das Gepäckschließfach', place: 'Gepäckraum', view: 'p4', coins: 20, needs: [],
  goal: 'Öffne Schließfach 13 von Dr. Helene Marwitz.', learn: 'Zwei Quellen verknüpfen: Die Liste nennt Nummern, die Anhänger zeigen Zeichen.',
  init: d => ({ w: Array(LOAD[d].length).fill(7) }),
  op(d, op, a, c, diff) {
    if (op === 'turn' && d.w[a?.[0]] !== undefined) { d.w[a[0]] = mod(d.w[a[0]] + (a[1] < 0 ? -1 : 1), SYMB.length); c.sfx('tick'); }
    if (op === 'open') { const k = lockerCode(diff); if (d.w.join() === k.join()) { c.sfx('unlock'); return true; } const n = d.w.filter((x: number, i: number) => x === k[i]).length; c.say(diff <= 1 ? `Das Schloss hält. ${n} von ${k.length} Zeichen sitzen richtig.` : 'Das Schloss hält. Die Reihenfolge der Zeichen stimmt noch nicht.'); c.sfx('deny'); }
    if (op === 'key') { if (c.has('key')) { c.drop('key'); c.s.puzzles.p4.via = 'Wartungsschlüssel'; c.say('Der Wartungsschlüssel dreht sich. Auch das ist ein Weg.'); return true; } c.say('Neben den Rädern sitzt ein kleines Schlüsselloch für die Wartung.'); }
  },
  onSolve(c) { c.give('gear36'); c.give('half_a'); c.doc('helene_anton'); c.doc('foto_halle'); c.sfx('door'); },
  controls: (d, _f, s) => [...d.w.map((x: number, i: number) => ({ id: 'w' + i, label: `Rad ${i + 1}`, value: SYMB[x], buttons: [{ label: 'Zurück', op: 'turn', a: [i, -1] }, { label: 'Weiter', op: 'turn', a: [i, 1] }] })), { id: 'open', label: 'Griff', buttons: [{ label: 'Öffnen', op: 'open' }, ...(s.structure === 'alt' ? [{ label: 'Wartungsschlüssel benutzen', op: 'key' }] : [])] }],
  hints: d => ['Auf dem Schild steht, was eingestellt werden muss: die Zeichen von Frau Marwitz’ Gepäck. Jedes Gepäckstück im Raum trägt einen Anhänger.', d === 4 ? 'Die Passagierliste nennt die Nummern in der Reihenfolge der Verladung. Beachte die Randnotiz: Das zuletzt verladene Stück kommt zuerst heraus.' : 'Die Passagierliste auf dem Schreibtisch nennt die Gepäcknummern von H. Marwitz in der Reihenfolge der Verladung. Suche zu jeder Nummer das Zeichen.', `Stelle ein: ${lockerCode(d).map(i => SYMB[i]).join(' – ')}. Dann den Griff drehen.`],
  solve: d => [...lockerCode(d).flatMap((x, i) => Array(mod(x - 7, 8)).fill(act('p4', 'turn', [i, 1]))), act('p4', 'open')],
  spec: { clues: 'Schild an Fach 13; Passagierliste auf dem Schreibtisch; sieben Gepäckanhänger an den Stücken im Raum (zwei gehören anderen Reisenden).', solution: 'Muschel – Stern – Lampe – Anker (Entdecker ohne Anker; Experte zusätzlich Fisch; Meister alle fünf rückwärts).', why: 'Liste: 219, 207, 240, 214 (222). Anhänger: 219 Muschel, 207 Stern, 240 Lampe, 214 Anker, 222 Fisch.', alt: 'In der Spielweise „Alternative Lösungswege“: Schlüsselbart (Werkstatt) und Schlüsselgriff (Postamt) zum Wartungsschlüssel verbinden und das Fach damit öffnen.', errors: 'Falsche Reihenfolge: Das Schloss hält; in den leichten Graden wird die Zahl richtiger Räder genannt.', access: 'Räder mit ausgeschriebenen Symbolnamen als Liste.', coop: 'Eine Person liest die Liste, die andere sucht Anhänger; die Räder sind für alle gleich.', save: 'Stellung jedes Rades.' },
};

const p3: PuzzleDef = {
  id: 'p3', level: 1, name: 'Das fehlende Zahnrad', place: 'Uhrmacherwerkstatt', view: 'p3', coins: 30, needs: ['p4'],
  goal: 'Setze das Uhrwerk der Stationsuhren instand.', learn: 'Drehrichtung und Übersetzung: Zwischenräder kehren die Richtung um, das Zähneverhältnis bestimmt das Tempo.',
  init: d => ({ slots: Object.fromEntries(pegsFor(d).map(p => [p, d === 0 && p === 'F' ? 'gear36' : null])), fixed: d === 0 ? ['F'] : [], runs: 0, last: null }),
  op(d, op, a, c, diff) {
    if (op === 'put' && a?.peg in d.slots && TEETH[a.item] && c.has(a.item) && !d.fixed.includes(a.peg)) { if (d.slots[a.peg]) c.s.inv.push(d.slots[a.peg]); c.s.inv.splice(c.s.inv.indexOf(a.item), 1); d.slots[a.peg] = a.item; d.last = null; c.sfx('gear'); }
    if (op === 'pull' && d.slots[a?.peg] && !d.fixed.includes(a.peg)) { c.s.inv.push(d.slots[a.peg]); d.slots[a.peg] = null; d.last = null; c.sfx('gear'); }
    if (op === 'run') {
      d.runs++; c.sfx('lever'); const r = runGears(d.slots); d.last = r;
      if (r.jam) { c.say(`Das Werk klemmt: ${r.jam} – die Räder stehen einander im Weg.`); c.sfx('deny'); return; }
      const f = r.speed.F ?? 0;
      if (!d.slots.F) return void c.say('Auf der Zeigerwelle sitzt noch kein Rad.');
      if (!f) return void c.say('Der Antrieb dreht sich, aber die Bewegung kommt nicht bei der Zeigerwelle an. Irgendwo greift nichts ineinander.');
      if (f < 0) return void c.say('Die Zeigerwelle dreht sich – aber rückwärts, gegen den Antrieb.');
      if (Math.abs(f - 1 / 3) > .001) return void c.say(`Richtung gut, Tempo falsch: Die Zeigerwelle macht ${f > 1 / 3 ? 'zu viele' : 'zu wenige'} Umläufe.`);
      if (diff >= 3) { const x = r.speed.S ?? 0; if (!x) return void c.say('Die Zeiger laufen richtig. Das Schlagwerk rechts steht noch still.'); if (Math.abs(x + .4) > .001) return void c.say('Die Zeiger laufen richtig, aber das Schlagwerk hat das falsche Tempo.'); }
      return true;
    }
  },
  onReset(d, c) { for (const [p, i] of Object.entries(d.slots)) if (i && !d.fixed.includes(p) && !c.has(i as string)) c.s.inv.push(i as string); if (c.has('gear36') && c.s.puzzles.p4 && !c.s.puzzles.p4.solved) c.s.inv.splice(c.s.inv.indexOf('gear36'), 1); },
  onSolve(c, d) { for (const g of Object.keys(TEETH)) c.drop(g); void d; c.doc('foto_werft'); c.say('Tick. Tack. Im ganzen Haus antworten die Uhren.'); c.sfx('clockwork'); },
  controls: (d, _f, s) => [...Object.keys(d.slots).map(p => ({ id: p, label: p === 'F' ? 'Zeigerwelle F' : p === 'S' ? 'Schlagwerk S' : `Achse ${p}`, value: d.slots[p] ? `${TEETH[d.slots[p]]} Zähne` : 'leer', buttons: d.fixed.includes(p) ? [] : d.slots[p] ? [{ label: 'Abnehmen', op: 'pull', a: { peg: p } }] : s.inv.filter(i => TEETH[i]).map(i => ({ label: `${TEETH[i]} Zähne aufstecken`, op: 'put', a: { peg: p, item: i } })) })), { id: 'run', label: 'Hebel', buttons: [{ label: 'Probelauf', op: 'run' }] }],
  status: d => (d.last?.jam ? 'klemmt' : ''),
  hints: d => ['Lies Ilse Tamms Zettel auf der Werkbank: Er sagt, wie schnell und in welche Richtung sich die Zeigerwelle drehen muss. Das Antriebsrad hat 12 Zähne.', 'Zwei Räder, die ineinandergreifen, drehen sich gegenläufig. Mit genau einem Zwischenrad stimmt die Richtung wieder. Das Tempo hängt nur vom ersten und letzten Rad ab: 12 Zähne treiben 36 Zähne mit einem Drittel des Tempos.' + (d >= 3 ? ' Fürs Schlagwerk gilt dasselbe: zwei Fünftel von 12 Zähnen führen auf 30.' : ''), `Stecke das Rad mit 24 Zähnen auf Achse A${d > 0 ? ' und das mit 36 Zähnen (aus Schließfach 13) auf die Zeigerwelle F' : ''}${d >= 3 ? ', dazu das Rad mit 30 Zähnen auf das Schlagwerk S' : ''}. B und C bleiben leer. Dann den Hebel ziehen. Das 24er-Rad liegt auf der Werkbank${d >= 3 ? ', das 30er im Regal' : ''}.`],
  solve: d => [{ t: 'take', id: 'gear24' }, ...(d >= 3 ? [{ t: 'take', id: 'gear30' } as Action] : []), act('p3', 'put', { peg: 'A', item: 'gear24' }), ...(d > 0 ? [act('p3', 'put', { peg: 'F', item: 'gear36' })] : []), ...(d >= 3 ? [act('p3', 'put', { peg: 'S', item: 'gear30' })] : []), act('p3', 'run')],
  spec: { clues: 'Zettel von Ilse Tamm (Werkbank); eingravierte Zähnezahlen; Räder: 24 (Werkbank), 18 (Kommode), 18 (Halle, neben den Koffern unter den Plakaten), 30 (Regal), 36 (Schließfach 13).', solution: 'Achse A: 24 Zähne, Zeigerwelle F: 36 Zähne; ab Experte Schlagwerk S: 30 Zähne.', why: '12/36 = 1/3 Tempo, ein Zwischenrad erhält die Richtung. Der Weg über B und C braucht zwei Zwischenräder und läuft daher rückwärts.', alt: 'Bewertet wird die echte Mechanik: Jede Anordnung mit richtigem Tempo und richtiger Richtung gilt.', errors: 'Klemmende Räder, fehlender Eingriff, falsche Richtung und falsches Tempo werden einzeln benannt.', access: 'Achsen und Räder als Liste; Ergebnis des Probelaufs als Text.', coop: 'Räder liegen in drei Räumen; Mitspieler können getrennt suchen. Gemeinsames Inventar.', save: 'Belegung jeder Achse, Zahl der Probeläufe.' },
};

const p2: PuzzleDef = {
  id: 'p2', level: 1, name: 'Die vier Bahnhofsuhren', place: 'Empfangshalle, Ostwand', view: 'p2', coins: 20, needs: ['p3'],
  goal: 'Stelle alle vier Uhren auf den Augenblick der Stille.', learn: 'Zeitliche Beziehungen als Kette rechnen.',
  init: () => ({ t: [0, 0, 0, 0] }),
  op(d, op, a, c) { if (op === 'set' && d.t[a?.[0]] !== undefined) { d.t[a[0]] = mod(d.t[a[0]] + (Math.sign(a[1]) * Math.min(60, Math.abs(a[1]) || 5)), 720); c.sfx('tick'); if (d.t.every((t: number, i: number) => t === CLOCK_SOL[i])) return true; } },
  onSolve(c) { c.doc('ton_ilse'); c.say('Vier Uhren, ein gemeinsamer Schlag. Hinter der Wand rastet etwas ein.'); c.sfx('chime'); c.s.flags.clocks = true; },
  controls: d => d.t.map((t: number, i: number) => ({ id: 'c' + i, label: CLOCKS[i], value: `${hhmm(t)} Uhr`, buttons: [{ label: '−1 h', op: 'set', a: [i, -60] }, { label: '−5 min', op: 'set', a: [i, -5] }, { label: '+5 min', op: 'set', a: [i, 5] }, { label: '+1 h', op: 'set', a: [i, 60] }] })),
  hints: d => ['Rechts neben den Uhren hängt das Stationsprotokoll vom Tag der Stille.', d <= 1 ? 'Beginne mit der Empfangsuhr. „Geht vor“ heißt: Sie zeigt eine spätere Zeit.' : 'Beginne mit der Gartenuhr, sie zeigt 4:10 Uhr. Geht sie dem Empfang 25 Minuten vor, ist es dort 25 Minuten früher. So hangelst du dich von Uhr zu Uhr.', `Empfang 3:45, Gärten 4:10, Konzerthaus 3:30, Observatorium 4:20.${d === 4 ? ' (Observatorium und Konzerthaus: Summe +20, Unterschied 50, also +35 und −15.)' : ''}`],
  solve: () => CLOCK_SOL.flatMap((t, i) => [...Array(Math.floor(t / 60)).fill(act('p2', 'set', [i, 60])), ...Array((t % 60) / 5).fill(act('p2', 'set', [i, 5]))]),
  spec: { clues: 'Stationsprotokoll neben den Uhren; bei Experte und Meister zusätzlich die Fahrzeit auf der Anzeigetafel (Gärten 50 Minuten).', solution: 'Empfang 3:45, Gärten 4:10, Konzerthaus 3:30, Observatorium 4:20.', why: 'Gärten 4:10 geht dem Empfang 25 min vor → 3:45. Konzerthaus 15 min nach → 3:30. Observatorium 50 min vor dem Konzerthaus → 4:20.', alt: 'Reihenfolge des Einstellens beliebig.', errors: 'Keine Fehlermeldung nötig: Die Uhren bleiben frei verstellbar, bis alle stimmen.', access: 'Uhrzeiten als Text, Schritte zu 5 Minuten und 1 Stunde.', coop: 'Jede Person kann eine Uhr übernehmen.', save: 'Zeit jeder Uhr.' },
};

const p5: PuzzleDef = {
  id: 'p5', level: 1, name: 'Die pneumatische Rohrpost', place: 'Rohrpostamt', view: 'p5', coins: 20, needs: [],
  goal: 'Schicke die Anforderung für das Ventilrad an die richtige Stelle.', learn: 'Räumliches Verfolgen eines Weges.',
  init: d => ({ g: pipeGrid(d), last: null }),
  op(d, op, a, c, diff) {
    const t: Tile = d.g[a?.[1]]?.[a?.[0]];
    if (op === 'rot' && t && !t.lock && t.k !== 'X') { t.r = mod(t.r + 1, 4); c.sfx('valve'); }
    if (op === 'send') {
      const r = sendCapsule(d.g); d.last = r; c.sfx('whoosh'); c.ev.push({ e: 'capsule', x: r });
      if (r.end === 'Fundbüro') { if (diff >= 3 && !r.stamped) { c.say('Die Kapsel kommt ungestempelt zurück. Sie muss über die Stempelstelle laufen.'); return; } return true; }
      c.say(r.end === 'stau' ? 'Die Kapsel bleibt stecken und fällt sacht zurück. Dort ist das Rohr nicht verbunden.' : r.end === 'wand' ? 'Das Rohr endet offen am Rand der Tafel. Die Kapsel kommt zurück.' : `Die Kapsel landet bei „${r.end}“ und kommt zurück: Dort weiß niemand etwas von einem Ventilrad.`);
    }
  },
  onSolve(c) { c.give('wheel'); c.give('half_b'); c.doc('jonas'); c.say('Es poltert im Rohr. Zurück kommen ein Ventilrad, eine halbe Karte und ein Zettel.'); },
  controls: d => [...d.g.flatMap((row: Tile[], y: number) => row.map((t, x) => ({ id: `${x}${y}`, label: `Zeile ${y + 1}, Spalte ${x + 1}${t.stamp ? ' (Stempelstelle)' : ''}`, value: t.k === 'X' ? 'verschlossen' : opens(t).map(o => ['rechts', 'oben', 'links', 'unten'][o]).sort().join(' + ') + (t.lock ? ' (fest)' : ''), buttons: t.k === 'X' || t.lock ? [] : [{ label: 'Drehen', op: 'rot', a: [x, y] }] }))), { id: 'send', label: 'Kapsel', buttons: [{ label: 'Abschicken', op: 'send' }] }],
  status: () => `Einlass links in Zeile 2. Ausgänge rechts, von oben: ${POST_DST.join(', ')}.`,
  hints: d => ['Schau ins Postbuch auf dem Tresen: Wo ist das Ventilrad gelandet? Daraus ergibt sich das Ziel der Kapsel.', 'Das Ziel ist das Fundbüro, der zweite Ausgang von oben.' + (d >= 3 ? ' Der Weg muss über das Feld mit dem Stempel führen.' : ' Verfolge den Weg vom Einlass links in der zweiten Zeile, Fliese für Fliese.'), `So läuft die Kapsel (Spalte/Zeile): ${PATHS[d].map(([x, y]) => `${x + 1}/${y + 1}`).join(' → ')}. Drehe jede dieser Fliesen, bis sie die vorige mit der nächsten verbindet.`],
  solve: d => { const g = pipeGrid(d); return [...PATHS[d].flatMap(([x, y]) => { const t: any = g[y][x]; return Array(t.lock ? 0 : mod(t.sol - t.r, 4)).fill(act('p5', 'rot', [x, y])); }), act('p5', 'send')]; },
  spec: { clues: 'Postbuch auf dem Tresen; Schilder an den Ausgängen.', solution: 'Durchgehendes Rohr vom Einlass (Zeile 2) zum Fundbüro (Ausgang 2); ab Experte über die Stempelstelle.', why: 'Das Postbuch hält fest, dass das Ventilrad liegen blieb und „dorthin kam, wo alles landet, was keiner sucht“.', alt: 'Jeder durchgehende Weg zum Fundbüro gilt.', errors: 'Stau, offenes Ende und falscher Empfänger werden unterschieden; die Kapsel fährt sichtbar bis zur Fehlerstelle.', access: 'Fliesen als Liste mit offenen Seiten in Worten.', coop: 'Mehrere können gleichzeitig Fliesen drehen.', save: 'Drehung jeder Fliese.' },
};

const p6: PuzzleDef = {
  id: 'p6', level: 1, name: 'Die Druckanzeige', place: 'Druckzentrale', view: 'p6', coins: 30, needs: [], needItems: ['wheel_full'],
  goal: 'Bringe alle Manometer in den grünen Bereich.', learn: 'Mehrere Größen gleichzeitig ausgleichen: Jedes Ventil wirkt auf bestimmte Anzeigen.',
  init: d => ({ v: Array(PRESS[d].v).fill(0), wheel: false }),
  op(d, op, a, c, diff) {
    const k = PRESS[diff];
    if (op === 'wheel') { if (c.has('wheel_full')) { c.drop('wheel_full'); d.wheel = true; c.s.flags.wheel = true; c.say('Das Handrad sitzt fest auf der Spindel.'); c.sfx('gear'); } else c.say(c.has('wheel') ? 'Das Rad rutscht auf der Spindel durch. Es fehlt eine Mutter, die es hält.' : 'Hier fehlt das Handrad. Nur ein blanker Vierkant ragt aus dem Ventil.'); return; }
    if (op === 'turn' && d.v[a?.[0]] !== undefined) {
      if (a[0] === 2 && !(d.wheel || (d.wheel = !!c.s.flags.wheel))) return void c.say('An Ventil C fehlt das Handrad.');
      d.v[a[0]] = Math.max(0, Math.min(5, d.v[a[0]] + Math.sign(a[1]))); c.sfx('valve');
      if (pressOk(k, d.v)) return true;
      if (k.max && gauges(k, d.v).every((g, i) => g >= k.band[i][0] && g <= k.band[i][1])) c.say(`Alle Zeiger stehen gut, aber zusammen sind es mehr als ${k.max} Stufen. Der Kessel lässt das nicht zu.`);
    }
  },
  onSolve(c) { c.doc('ton_helene'); c.say('Ein tiefes Summen steigt durch die Rohre. Die Station hat wieder Druck.'); c.sfx('steam'); },
  controls: (d, diff, s) => { const k = PRESS[diff]; return [...d.v.map((v: number, i: number) => ({ id: 'v' + i, label: `Ventil ${'ABCDE'[i]}`, value: i === 2 && !(d.wheel || s.flags.wheel) ? 'Handrad fehlt' : `Stufe ${v}`, buttons: i === 2 && !(d.wheel || s.flags.wheel) ? [{ label: 'Handrad aufsetzen', op: 'wheel' }] : [{ label: 'Zu', op: 'turn', a: [i, -1] }, { label: 'Auf', op: 'turn', a: [i, 1] }] })), ...gauges(k, d.v).map((g, i) => ({ id: 'g' + i, label: `Manometer ${i + 1}`, value: `${g} bar, grün bei ${k.band[i][0]}${k.band[i][1] > k.band[i][0] ? '–' + k.band[i][1] : ''}`, buttons: [] }))]; },
  hints: d => [d === 0 ? 'Auf dem Tisch liegt der Leitungsplan. Er zeigt, welches Ventil auf welches Manometer wirkt.' : 'Ventil C braucht ein Handrad. Die Rohrpost bringt eines; eine passende Mutter liegt auf dem Tisch der Druckzentrale. Verbinde beide im Inventar. Der Leitungsplan zeigt, welches Ventil wohin wirkt.', 'Beginne bei dem Manometer, das nur von wenigen Ventilen abhängt, und probiere dort die wenigen Möglichkeiten durch. ' + (d >= 3 ? 'Ventil E senkt Manometer 2.' : 'Ventil B wirkt auf die ersten beiden Manometer zugleich.'), `Eine Lösung: ${pressSolutions(PRESS[d])[0].map((v, i) => `${'ABCDE'[i]} ${v}`).join(', ')}.`],
  solve: d => [...pressSolutions(PRESS[d])[0].flatMap((v, i) => Array(v).fill(act('p6', 'turn', [i, 1])))],
  spec: { clues: 'Leitungsplan auf dem Tisch der Druckzentrale; grüne Bereiche auf den Manometern; Handrad aus der Rohrpost, Mutter auf dem Tisch.', solution: 'Siehe Komplettlösung je Schwierigkeitsgrad; mehrere Einstellungen können gültig sein.', why: 'Der Plan gibt die Wirkung jedes Ventils an. Manometer 1 hängt nur von A und B ab, damit bleiben wenige Fälle.', alt: 'Jede Einstellung im grünen Bereich gilt.', errors: 'Manometer reagieren sofort; ab Meister meldet der Kessel, wenn die Gesamtöffnung zu groß ist.', access: 'Zahlenwerte und Zielbereiche als Text, Bereich zusätzlich schraffiert.', coop: 'Ventile können gleichzeitig von verschiedenen Personen bedient werden.', save: 'Stufe jedes Ventils, montiertes Handrad.' },
};

const p7: PuzzleDef = {
  id: 'p7', level: 1, name: 'Die Lichtbotschaft', place: 'Signallampe am Rosenfenster', view: 'p7', coins: 30, needs: [], needItems: ['codekey'],
  goal: 'Beantworte das Lichtsignal aus der Tiefe.', learn: 'Einen Zeichenschlüssel anwenden: erst verstehen, dann antworten.',
  init: () => ({ seq: '', card: false }),
  op(d, op, a, c, diff) {
    if (op === 'card') { if (c.has('codekey')) { c.drop('codekey'); c.doc('zeichenschluessel'); d.card = c.s.flags.card = true; c.say('Die Karte rastet ein. Die Lampe ist frei.'); c.sfx('unlock'); } else c.say(c.has('half_a') || c.has('half_b') ? 'Der Kartenschlitz braucht die ganze Schlüsselkarte, nicht nur eine Hälfte.' : 'Ein Kartenschlitz: „Nur mit Zeichenschlüssel“.'); return; }
    if (!(d.card || c.s.flags.card)) { c.say('Die Tasten sind gesperrt. Im Schlitz fehlt die Schlüsselkarte.'); return; }
    if (op === 'key' && ['s', 'l', ' '].includes(a) && d.seq.length < 16) { if (a !== ' ' || (d.seq && !d.seq.endsWith(' '))) d.seq += a; c.ev.push({ e: 'blink', x: a }); c.sfx(a === 'l' ? 'long' : a === 's' ? 'short' : 'click'); }
    if (op === 'clear') { d.seq = ''; c.sfx('click'); }
    if (op === 'send') {
      const q = d.seq.trim(); c.sfx('lever'); c.ev.push({ e: 'signal', x: q }); if (q === REPLY[diff]) return true;
      const w = q.split(' ').map((x: string) => SIGN_TABLE.find(t => t[0] === x)?.[1]);
      c.say(!q ? 'Der Streifen ist leer.' : w.includes(undefined) ? 'Draußen bleibt es dunkel. Mindestens ein Zeichen steht nicht im Schlüssel.' : `Du hast gesendet: „${w.join(' – ')}“. Die Kuppel wartet noch auf die richtige Antwort.`); c.sfx('deny'); d.seq = '';
    }
  },
  onSolve(c) { c.say('In der Ferne flackert die Kuppel auf – dreimal kurz, zweimal lang, und dann ein warmes, ruhiges Leuchten.'); c.sfx('chime'); c.s.flags.answered = true; },
  controls: (d, _f, s) => (d.card || s.flags.card ? [{ id: 'tape', label: 'Papierstreifen', value: glyph(d.seq) || 'leer', buttons: [{ label: 'Kurz', op: 'key', a: 's' }, { label: 'Lang', op: 'key', a: 'l' }, { label: 'Pause', op: 'key', a: ' ' }, { label: 'Löschen', op: 'clear' }] }, { id: 'send', label: 'Lampe', buttons: [{ label: 'Senden', op: 'send' }] }] : [{ id: 'card', label: 'Kartenschlitz', value: 'leer', buttons: [{ label: 'Schlüsselkarte einlegen', op: 'card' }] }]),
  hints: d => ['Zwei halbe Karten ergeben den Zeichenschlüssel: eine liegt in Schließfach 13, eine kommt mit der Rohrpost. Verbinde sie im Inventar und lege die Karte ein.', 'Die Kuppel sendet „Wir suchen – eine Antwort“. Was man darauf erwidert, steht in der Dienstvorschrift am Rosenfenster.' + (d === 4 ? ' Achtung: Im Gegenlicht wird jedes Zeichen rückwärts gesendet.' : ''), `Sende: ${REPLY[d].split(' ').map(glyph).join('  –  ')} (● kurz, ▬ lang, dazwischen jeweils Pause).`],
  solve: d => [...[...REPLY[d]].map(x => act('p7', 'key', x)), act('p7', 'send')],
  spec: { clues: 'Signal aus der Einleitung, sichtbar durch das Rosenfenster und im Tagebuch; Zeichenschlüssel aus zwei Hälften; Dienstvorschrift rechts vom Rosenfenster.', solution: 'Entdecker: „Ich höre“. Anfänger/Normal: „Ich höre – Ich komme“. Experte: davor „Ein Freund“. Meister: wie Experte, jedes Zeichen gespiegelt.', why: 'Signal: drei kurz = „Wir suchen“, zwei lang = „eine Antwort“. Die Vorschrift nennt die Erwiderung in Worten; der Schlüssel übersetzt sie in Zeichen.', alt: 'Keine.', errors: 'Unbekannte Zeichen und verständliche, aber falsche Antworten werden unterschieden; Letztere werden übersetzt angezeigt.', access: 'Zeichen stehen als ●/▬ auf dem Streifen; kein Ton und kein Blinken nötig.', coop: 'Streifen ist gemeinsam; der Bediener wird angezeigt.', save: 'Eingelegte Karte, bisheriger Streifen.' },
};

const p8: PuzzleDef = {
  id: 'p8', level: 1, name: 'Der große Stationsmechanismus', place: 'Hauptpult in der Hallenmitte', view: 'p8', coins: 50, needs: ['p1', 'p2', 'p6', 'p7'],
  goal: 'Starte den Zentralaufzug.', learn: 'Ergebnisse der anderen Rätsel zusammenführen.',
  init: d => ({ ticket: false, t: 0, dest: 0, order: [], easy: d === 0 }),
  op(d, op, a, c, diff) {
    if (op === 'ticket') { if (c.has('ticket')) { c.drop('ticket'); d.ticket = true; c.sfx('take'); c.say('Die Fahrkarte verschwindet im Schlitz. Das Pult erwacht.'); } else if (!d.ticket) c.say('Ein Schlitz für eine Fahrkarte.'); return; }
    if (op === 'time') { d.t = mod(d.t + Math.sign(a) * Math.min(60, Math.abs(a)), 720); c.sfx('tick'); }
    if (op === 'dest') { d.dest = mod(d.dest + 1, DEST.length); c.sfx('dial'); }
    if (op === 'lever' && a >= 0 && a < 4 && !d.order.includes(a)) {
      if (!d.ticket) { c.say('Die Hebel sind gesperrt, bis eine gültige Fahrkarte eingelegt ist.'); return; }
      d.order.push(a); c.sfx('lever');
      if (d.order.length === 4) {
        const bad = d.order.join() !== LEVER_ORDER.join() ? 'Die Hebel springen zurück: falsche Reihenfolge.' : DEST[d.dest] !== 'Zentrum' ? 'Die Hebel springen zurück: Die Zielscheibe passt nicht zur Fahrkarte.' : d.t !== consoleTime(diff) ? 'Die Hebel springen zurück: Die Pultuhr zeigt nicht die verlangte Zeit.' : null;
        if (bad) { d.order = []; c.say(bad); c.sfx('deny'); return; } return true;
      }
    }
    if (op === 'reset') { d.order = []; c.sfx('click'); }
  },
  onReset(d, c) { if (d.ticket) { const k = c.s.archive.indexOf('ticket'); if (k >= 0) c.s.archive.splice(k, 1); if (!c.s.inv.includes('ticket')) c.s.inv.push('ticket'); } },
  onSolve(c) { c.s.flags.lift = true; c.ev.push({ e: 'transform' }); },
  controls: d => [{ id: 'ticket', label: 'Kartenschlitz', value: d.ticket ? 'Fahrkarte liegt ein' : 'leer', buttons: d.ticket ? [] : [{ label: 'Fahrkarte einlegen', op: 'ticket' }] }, { id: 't', label: 'Pultuhr', value: `${hhmm(d.t)} Uhr`, buttons: [{ label: '−1 h', op: 'time', a: -60 }, { label: '−5 min', op: 'time', a: -5 }, { label: '+5 min', op: 'time', a: 5 }, { label: '+1 h', op: 'time', a: 60 }] }, { id: 'dest', label: 'Zielscheibe', value: DEST[d.dest], buttons: [{ label: 'Weiterdrehen', op: 'dest' }] }, ...LEVERS.map((n, i) => ({ id: 'l' + i, label: `Hebel „${n}“`, value: d.order.includes(i) ? `gezogen (${d.order.indexOf(i) + 1}.)` : 'oben', buttons: d.order.includes(i) ? [] : [{ label: 'Ziehen', op: 'lever', a: i }] })), { id: 'reset', label: 'Hebel', buttons: [{ label: 'Alle zurückstellen', op: 'reset' }] }],
  hints: d => ['Lege die Fahrkarte ein. Die Dienstvorschrift am Rosenfenster beschreibt auch, wie der Aufzug gestartet wird.', `Die Pultuhr braucht ${d === 4 ? 'die Ankunftszeit: Empfangszeit plus Fahrzeit ins Zentrum (Anzeigetafel)' : 'die Zeit der Empfangsuhr im Augenblick der Stille'}. Die Zielscheibe steht auf dem Ziel deiner Fahrkarte. Reihenfolge der Hebel: Druck zuerst, Fahrt zuletzt.`, `Pultuhr ${hhmm(consoleTime(d))}, Zielscheibe Zentrum, Hebel: Druck, Licht, Uhr, Fahrt.`],
  solve: d => [act('p8', 'ticket'), ...Array(Math.floor(consoleTime(d) / 60)).fill(act('p8', 'time', 60)), ...Array((consoleTime(d) % 60) / 5).fill(act('p8', 'time', 5)), ...Array(4).fill(act('p8', 'dest')), ...LEVER_ORDER.map(i => act('p8', 'lever', i))],
  spec: { clues: 'Dienstvorschrift (Reihenfolge); Empfangsuhr (Zeit); Fahrkarte (Ziel); bei Meister Fahrzeit auf der Anzeigetafel.', solution: 'Fahrkarte einlegen, Pultuhr 3:45 (Meister 4:20), Zielscheibe Zentrum, Hebel Druck – Licht – Uhr – Fahrt.', why: 'Jede Einstellung ist das Ergebnis eines früheren Rätsels, die Reihenfolge steht in der Vorschrift.', alt: 'Einstellungen in beliebiger Reihenfolge; nur die Hebel haben eine feste Folge.', errors: 'Hebel springen zurück und nennen den Grund.', access: 'Alle Bedienelemente als Liste.', coop: 'Vier Hebel können von verschiedenen Personen gezogen werden; der Server ordnet gleichzeitige Eingaben.', save: 'Karte, Uhr, Ziel und gezogene Hebel.' },
};

const done = (s: GameState, i: string) => !!s.puzzles[i]?.solved;
const guided = (s: GameState, i: string) => s.structure !== 'guided' || done(s, i);
register({
  n: 1, key: 'level1', name: 'Die vergessene Empfangshalle', sub: 'Level 1', intro: intro1, outro: outro1, fragment: 'zeit', goal: 'Die Empfangsstation reaktivieren und den Zentralaufzug starten.', voice: ARCHIV, choice: CHOICE1, music: 'empfang',
  rooms: { p4: 'west_s', gepaeck: 'west_s', regal: 'west_s', r_west_s: 'west_s', p3: 'west_n', bench: 'west_n', kommode: 'west_n', r_west_n: 'west_n', p5: 'east_s', schalter: 'east_s', r_east_s: 'east_s', p6: 'east_n', plan: 'east_n', r_east_n: 'east_n' },
  puzzles: [p1, p2, p3, p4, p5, p6, p7, p8], docs: docs1,
  items: [
    { id: 'ticket', level: 1, name: 'Fahrkarte ins Zentrum', text: 'Einfache Fahrt, frisch gelocht. Das Papier ist hundert Jahre alt, die Tinte noch feucht.', model: 'card', scale: 6 },
    { id: 'gear18a', level: 1, name: 'Kupferrad, 18 Zähne', text: 'Ein kleines Zahnrad. Auf der Nabe ist „18“ eingeschlagen.', model: 'gear18', scale: 4 }, { id: 'gear18b', level: 1, name: 'Kupferrad, 18 Zähne', text: 'Ein kleines Zahnrad. Auf der Nabe ist „18“ eingeschlagen.', model: 'gear18', scale: 4 },
    { id: 'gear24', level: 1, name: 'Messingrad, 24 Zähne', text: 'Sauber geölt, als hätte es jemand gestern erst abgelegt. Gravur: „24“.', model: 'gear24', scale: 3.4 },
    { id: 'gear30', level: 1, name: 'Kupferrad, 30 Zähne', text: 'Ein mittelgroßes Rad mit fünf Speichen. Gravur: „30“.', model: 'gear30', scale: 2.8 },
    { id: 'gear36', level: 1, name: 'Messingrad, 36 Zähne', text: 'Das größte der Räder, in ein Taschentuch mit den Buchstaben H. M. gewickelt. Gravur: „36“.', model: 'gear36', scale: 2.4 },
    { id: 'half_a', level: 1, name: 'Halbe Schlüsselkarte (links)', text: 'Links stehen Zeichen aus Punkten und Strichen. Der rechte Rand ist sauber durchtrennt.', model: 'halfkey', scale: 5, detail: 'Auf der Rückseite: „Zwei Hälften, zwei Hände. Niemand soll allein nach oben rufen. H. M.“' },
    { id: 'half_b', level: 1, name: 'Halbe Schlüsselkarte (rechts)', text: 'Rechts stehen Bedeutungen in Worten. Der linke Rand ist sauber durchtrennt.', model: 'halfkey', scale: 5 },
    { id: 'codekey', level: 1, name: 'Zeichenschlüssel', text: 'Beide Hälften zusammengefügt. Passt in einen Kartenschlitz.', model: 'halfkey', scale: 5 },
    { id: 'wheel', level: 1, name: 'Ventilrad', text: 'Ein rotes Handrad mit Vierkantloch. Ohne Mutter hält es nicht.', model: 'wheel', scale: 2.4 }, { id: 'nut', level: 1, name: 'Messingmutter', text: 'Eine schwere Sechskantmutter.', model: 'nut', scale: 10 },
    { id: 'wheel_full', level: 1, name: 'Ventilrad mit Mutter', text: 'Bereit zum Aufsetzen.', model: 'wheel', scale: 2.4 },
    { id: 'keybit', level: 1, name: 'Schlüsselbart', text: 'Der Bart eines kleinen Schlüssels. Der Griff fehlt.', model: 'keybit', scale: 9 }, { id: 'keybow', level: 1, name: 'Schlüsselgriff', text: 'Ein Ring mit Gewinde. Eingraviert: „Wartung“.', model: 'keybow', scale: 11 }, { id: 'key', level: 1, name: 'Wartungsschlüssel', text: 'Öffnet laut Gravur „alle Fächer, im Notfall und mit gutem Gewissen“.', model: 'key', scale: 8 },
    { id: 'medal', level: 1, name: 'Gründungsmedaille', text: 'Auf der einen Seite ein Wal, auf der anderen drei Punkte und zwei Striche.', model: 'medal', scale: 11, detail: 'Am Rand steht: „Licht ist eine Frage.“' },
  ],
  combos: [
    { x: 'half_a', y: 'half_b', out: 'codekey', text: 'Die Schnittkanten passen genau. Der Zeichenschlüssel ist vollständig.' },
    { x: 'wheel', y: 'nut', out: 'wheel_full', text: 'Die Mutter passt auf das Gewinde. Jetzt lässt sich das Rad befestigen.' },
    { x: 'keybit', y: 'keybow', out: 'key', text: 'Der Bart schraubt sich in den Griff: ein Wartungsschlüssel.' },
  ],
  secrets: [
    { id: 's1_plakat', level: 1, name: 'Hinter dem Plakat', where: 'Empfangshalle, drittes Reiseplakat: Es hängt an einem Scharnier.', text: 'Der Rahmen schwingt auf. Dahinter steckt ein nie abgeschickter Brief der Gründerin.', doc: 'helene_geheim1' },
    { id: 's1_wal', level: 1, name: 'Die Medaille des Wals', where: 'Empfangshalle, Südseite des Wal-Sockels: eine runde Plakette lässt sich drücken.', text: 'Die Plakette gibt nach, und eine Medaille rollt dir entgegen.', give: ['medal'] },
    { id: 's1_licht', level: 1, name: 'Das vierte Licht', where: 'Aussichtsfernrohr am nordöstlichen Fenster, nachdem die Lichtbotschaft beantwortet ist.', text: 'Weit hinter der Kuppel, wo keine Karte etwas verzeichnet, blinkt ein viertes Licht. Kurz, lang. „Ich höre.“', doc: 'viertes_licht', needs: s => (done(s, 'p7') ? null : 'Durch das Fernrohr siehst du die große Kuppel. Dahinter ist es still. Vielleicht lohnt sich ein zweiter Blick, wenn die Lichtbotschaft beantwortet ist.') },
  ],
  pickups: {
    gear24: { item: 'gear24' }, gear18a: { item: 'gear18a' }, gear18b: { item: 'gear18b' }, gear30: { item: 'gear30' }, nut: { item: 'nut' },
    keybit: { item: 'keybit', cond: s => s.structure === 'alt', text: 'Ein abgebrochener Schlüsselbart. Im Augenblick brauchst du ihn nicht.' }, keybow: { item: 'keybow', cond: s => s.structure === 'alt', text: 'Ein Schlüsselgriff ohne Bart. Im Augenblick brauchst du ihn nicht.' },
  },
  doors: [
    { id: 'west_s', name: 'Gepäckraum', open: s => guided(s, 'p1'), why: 'Die Tür zum Gepäckraum öffnet nur für Reisende mit Fahrkarte. Der Automat steht gleich links daneben.' },
    { id: 'west_n', name: 'Uhrmacherwerkstatt', open: s => guided(s, 'p4'), why: 'Die Werkstatt ist verriegelt. An der Tür steht: „Zutritt mit Ersatzteil aus Fach 13“.' },
    { id: 'east_s', name: 'Rohrpostamt', open: s => guided(s, 'p2'), why: 'Das Postamt öffnet nach Stationszeit. Erst müssen die vier Uhren gestellt sein.' },
    { id: 'east_n', name: 'Druckzentrale', open: s => guided(s, 'p5'), why: 'An der Tür hängt ein Schild: „Handrad in Reparatur. Bitte Rohrpost abwarten.“' },
  ],
  objective(s) {
    if (s.levelsDone.includes(1)) return 'Die Empfangshalle ist erwacht.'; if (done(s, 'p8')) return 'Steige in den gläsernen Aufzug.';
    for (const [i, t] of [['p1', 'Stelle am Automaten eine Fahrkarte aus.'], ['p4', 'Öffne Schließfach 13 im Gepäckraum.'], ['p3', 'Repariere das Uhrwerk in der Werkstatt.'], ['p2', 'Stelle die vier Bahnhofsuhren.'], ['p5', 'Hole das Ventilrad mit der Rohrpost.'], ['p6', 'Bringe die Druckzentrale in den grünen Bereich.'], ['p7', 'Beantworte das Lichtsignal am Rosenfenster.'], ['p8', 'Starte am Hauptpult den Zentralaufzug.']]) if (!done(s, i)) return t;
    return '';
  },
});
export { p1, p2, p3, p4, p5, p6, p7, p8 };
