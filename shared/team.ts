/** Aufgaben für zwei Personen: Jede Hälfte allein genügt nicht. Allein spielbar durch Umwenden des Blattes. */
import type { Diff } from './core';
export interface Haelfte { titel: string; zeilen: [string, string][]; feld?: { n: number; zu?: number[]; start?: number; ziel?: number } }
export interface Teamaufgabe { name: string; auftrag: string; A: Haelfte; B: Haelfte; tasten: string[]; laenge: number | null; max: number; pruef: (a: number[]) => boolean; beispiel: number[] }
const NAMEN = ['Muschel', 'Stern', 'Lampe', 'Anker', 'Welle', 'Krone']; const CODES = ['kurz kurz', 'kurz lang', 'lang kurz', 'lang lang', 'kurz kurz lang', 'lang kurz kurz', 'kurz lang kurz', 'lang lang kurz', 'lang kurz lang'];
const RANG = ['den kleinsten Wert', 'den zweitkleinsten Wert', 'den zweitgrößten Wert', 'den größten Wert'];
const zufall = (s: number) => () => { s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
/** Kürzester Weg im Feld als Richtungen 0 hoch, 1 rechts, 2 runter, 3 links; null, wenn es keinen gibt. */
export function weg(n: number, zu: number[], von: number, bis: number): number[] | null {
  const vor = new Map<number, [number, number]>([[von, [-1, -1]]]), q = [von]; for (const c of q) { if (c === bis) { const r: number[] = []; let x = c; while (x !== von) { const [p, d] = vor.get(x)!; r.unshift(d); x = p; } return r; } for (let d = 0; d < 4; d++) { const z = geh(n, c, d); if (z >= 0 && !zu.includes(z) && !vor.has(z)) { vor.set(z, [c, d]); q.push(z); } } } return null;
}
function geh(n: number, c: number, d: number) { const x = c % n, y = Math.floor(c / n), X = x + [0, 1, 0, -1][d], Y = y + [-1, 0, 1, 0][d]; return X < 0 || Y < 0 || X >= n || Y >= n ? -1 : Y * n + X; }
export function teamaufgabe(seed: number, nr: number, diff: Diff): Teamaufgabe {
  const r = zufall(seed * 6151 + nr * 7877 + 11), R = (n: number) => Math.floor(r() * n), misch = <T>(a: T[]) => { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = R(i + 1); [b[i], b[j]] = [b[j], b[i]]; } return b; };
  if (nr % 3 === 0) {
    const c = misch(CODES).slice(0, 6), L = [2, 3, 3, 4, 5][diff], s = Array.from({ length: L }, () => R(6));
    return { name: 'Lichtzeichen', auftrag: 'Eine Lampe sendet Zeichen. Gebt die Bilder in der richtigen Reihenfolge ein.', A: { titel: 'Zeichentafel', zeilen: NAMEN.map((n, i) => [n, c[i]]) }, B: { titel: 'Empfangene Zeichen', zeilen: s.map((x, i) => [`${i + 1}. Zeichen`, c[x]]) }, tasten: NAMEN, laenge: L, max: L, pruef: a => a.join() === s.join(), beispiel: s };
  }
  if (nr % 3 === 1) {
    const n = [4, 4, 5, 6, 6][diff], mind = [3, 4, 5, 6, 8][diff]; let zu: number[] = [], a = 0, b = 1, w: number[] | null = null;
    for (let v = 0; v < 400 && !(w && w.length >= mind); v++) { zu = misch(Array.from({ length: n * n }, (_, i) => i)).slice(0, Math.floor(n * n * .3)); const frei = misch(Array.from({ length: n * n }, (_, i) => i).filter(i => !zu.includes(i))); [a, b] = frei; w = weg(n, zu, a, b); }
    const lauf = (x: number[]) => { let c = a; for (const d of x) { c = geh(n, c, d); if (c < 0 || zu.includes(c)) return -1; } return c; };
    return { name: 'Dunkler Gang', auftrag: 'Führt das Tauchboot vom Start zum Ziel, ohne an einen Felsen zu stoßen.', A: { titel: 'Karte der Felsen', zeilen: [], feld: { n, zu } }, B: { titel: 'Karte mit Start und Ziel', zeilen: [], feld: { n, start: a, ziel: b } }, tasten: ['hoch', 'rechts', 'runter', 'links'], laenge: null, max: 24, pruef: x => lauf(x) === b, beispiel: w ?? [] };
  }
  const k = diff < 2 ? 3 : 4, wer = misch(NAMEN).slice(0, k), werte = misch(Array.from({ length: 18 }, (_, i) => i + 2)).slice(0, k), sort = [...werte].sort((x, y) => x - y), rang = misch(Array.from({ length: k }, (_, i) => i)), s = rang.map(x => werte.indexOf(sort[x])); const T = k === 3 ? ['den kleinsten Wert', 'den mittleren Wert', 'den größten Wert'] : RANG;
  return { name: 'Die Anzeigen', auftrag: 'Drückt die Tasten in der Reihenfolge, die das andere Blatt verlangt.', A: { titel: 'Anzeigen', zeilen: wer.map((n, i) => [n, String(werte[i])]) }, B: { titel: 'Reihenfolge', zeilen: rang.map((x, i) => [`${i + 1}. Taste`, `hat ${T[x]}`]) }, tasten: wer, laenge: k, max: k, pruef: x => x.join() === s.join(), beispiel: s };
}
