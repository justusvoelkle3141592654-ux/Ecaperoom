/** Gibt alle Sprechertexte als JSON aus: { sprecher: [[datei, text], …] }. Aufruf: npx tsx tools/voice-lines.ts [levelnummer] */
import '../shared/levels'; import { LEVELS } from '../shared/core';
const v: Record<string, [string, string][]> = {}; const a = (k: string, id: string, t: string) => (v[k] ??= []).push([id, t.replace(/\n+/g, ' ').replace(/[„“]/g, '').replace(/§/g, 'Paragraf')]);
const nur = Number(process.argv[2] ?? 0);
for (const L of LEVELS) { if (nur && L.n !== nur) continue;
  L.intro.forEach((t, i) => a('archiv', `intro${L.n}_${i}`, t)); L.outro.forEach((t, i) => a('archiv', `outro${L.n}_${i}`, t)); Object.entries(L.voice ?? {}).forEach(([k, t]) => a('archiv', 'archiv_' + k, t)); L.choice?.opts.forEach(o => a('archiv', 'archiv_wahl_' + o.v, o.re));
  L.docs.filter(d => d.voice).forEach(d => a(d.voice!, 'doc_' + d.id, typeof d.text === 'string' ? d.text : d.text(2))); }
console.log(JSON.stringify(v, null, 1));
