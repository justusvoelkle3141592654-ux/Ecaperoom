/** Gibt alle Sprechertexte eines Levels als JSON aus: { sprecher: [[datei, text], …] }. */
import '../shared/levels'; import { intro1, outro1, docs1, ARCHIV, CHOICE1 } from '../shared/content1';
const v: Record<string, [string, string][]> = {}; const a = (k: string, id: string, t: string) => (v[k] ??= []).push([id, t.replace(/\n+/g, ' ').replace(/[„“]/g, '').replace(/§/g, 'Paragraf')]);
intro1.forEach((t, i) => a('archiv', `intro1_${i}`, t)); outro1.forEach((t, i) => a('archiv', `outro1_${i}`, t)); Object.entries(ARCHIV).forEach(([k, t]) => a('archiv', 'archiv_' + k, t)); CHOICE1.opts.forEach(o => a('archiv', 'archiv_wahl_' + o.v, o.re)); docs1.filter(d => d.voice).forEach(d => a(d.voice!, 'doc_' + d.id, typeof d.text === 'string' ? d.text : d.text(2)));
console.log(JSON.stringify(v, null, 1));
