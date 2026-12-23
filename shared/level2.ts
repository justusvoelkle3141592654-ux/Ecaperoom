import { register, rng, mod, type PuzzleDef, type Diff, type Action } from './core';
import { act, rep, isDone as done, guided, intIn, perms, ringStep } from './kit';
import { docs2, intro2, outro2, ARCHIV2, CHOICE2 } from './content2';
export const ZEIT = ['Morgendämmerung', 'Vormittag', 'Mittag', 'Nachmittag', 'Abendrot', 'Nacht'];
// ------------------------------------------------------------------ G1 Schlafende Blüten
export const BLUMEN = [{ n: 'Mittagsblume', z: 2, f: 'rosa' }, { n: 'Winde', z: 0, f: 'blau' }, { n: 'Königin der Nacht', z: 5, f: 'weiß' }, { n: 'Ringelblume', z: 1, f: 'orange' }, { n: 'Nachtkerze', z: 4, f: 'gelb' }];
const G1N = [3, 4, 5, 5, 5];
export const g1sol = (d: Diff) => BLUMEN.slice(0, G1N[d]).map((b, i) => (d >= 3 && i === 3 ? mod(b.z - 1, 6) : d === 4 && i === 0 ? mod(b.z + 1, 6) : b.z));
const g1: PuzzleDef = {
  id: 'g1', level: 2, name: 'Die schlafenden Blüten', place: 'Blumenuhr, Südwesten der Gärten', view: 'g1', coins: 10, needs: [],
  goal: 'Gib jeder Blume das Licht, bei dem sie erwacht.', learn: 'Angaben aus einem Tagebuch in eine Reihenfolge übersetzen.',
  init: d => ({ t: Array(G1N[d]).fill(3) }),
  op(d, op, a, c, df) {
    if (op === 'set' && intIn(a?.[0], 0, d.t.length - 1)) { d.t[a[0]] = mod(d.t[a[0]] + Math.sign(a[1]), 6); c.sfx('dial'); }
    if (op === 'start') { const w = g1sol(df), k = d.t.filter((x: number, i: number) => x === w[i]).length; if (k === w.length) return true; c.sfx('deny'); c.say(df <= 2 ? `Das Beet wird hell. ${k === 0 ? 'Keine Blüte regt' : k === 1 ? 'Eine Blüte regt' : k + ' Blüten regen'} sich, die übrigen schlafen weiter.` : 'Ein paar Blätter zittern, dann schläft das Beet weiter.'); }
  },
  onSolve(c) { c.doc('blumenbild'); c.say('Knospe um Knospe geht auf. Zum ersten Mal seit hundert Jahren stehen alle zugleich in Blüte.'); c.sfx('chime'); },
  controls: d => [...d.t.map((t: number, i: number) => ({ id: 'b' + i, label: `Lampe über Beet ${i + 1} (${BLUMEN[i].n})`, value: ZEIT[t], buttons: [{ label: 'Früher', op: 'set', a: [i, -1] }, { label: 'Später', op: 'set', a: [i, 1] }] })), { id: 'go', label: 'Tageshebel', buttons: [{ label: 'Tag beginnen', op: 'start' }] }],
  hints: d => ['Edgars Gartentagebuch liegt auf der Bank neben dem Beet. Er schreibt auf, wann welche Blume aufgeht.', d >= 3 ? 'Ordne zuerst die fünf Blumen den Tageszeiten zu. Achte dann auf die Randnotiz: Nicht jede Lampe zeigt an, was sie leuchtet.' : 'Die Winde macht den Anfang. Von ihr aus lässt sich jede andere Blume abzählen.', g1sol(d).map((z, i) => `Beet ${i + 1}: ${ZEIT[z]}`).join('. ') + '. Dann den Tageshebel ziehen.'],
  solve: d => [...g1sol(d).flatMap((z, i) => rep(Math.abs(ringStep(3, z, 6)), act('g1', 'set', [i, Math.sign(ringStep(3, z, 6))]))), act('g1', 'start')],
  spec: { clues: 'Gartentagebuch von Edgar Lund auf der Bank; Namensschilder an den Beeten; ab Experte Randnotiz zu falsch angeschlossenen Lampen.', solution: 'Mittagsblume Mittag, Winde Morgendämmerung, Königin der Nacht Nacht, Ringelblume Vormittag, Nachtkerze Abendrot. Experte: Lampe 4 eine Stufe früher (Morgendämmerung). Meister: zusätzlich Lampe 1 eine Stufe später (Nachmittag).', why: 'Das Tagebuch ordnet die Blumen nach ihrem Erwachen; die Tageszeiten stehen in fester Folge am Drehknopf. Eine Lampe, die eine Stufe später leuchtet als angezeigt, muss eine Stufe früher eingestellt werden.', alt: 'Bis „Normal“ lässt sich die Zahl der richtigen Lampen durch Probieren eingrenzen.', errors: 'Der Hebel federt zurück; bis „Normal“ nennt das Spiel die Zahl der wachen Blüten.', access: 'Tageszeiten als Wort am Knopf und in der Liste, nicht nur als Farbe.', coop: 'Eine Person liest das Tagebuch, die andere stellt die Lampen.', save: 'Stellung jeder Lampe.' },
};
// ------------------------------------------------------------------ G2 Zerbrochener Regenbogen
export interface Prisma { m: [number, number][]; sol: number[]; start: number[]; ziel: string[] }
export const PW = 7, PH_ = 5, FARBEN = ['Rot', 'Grün', 'Blau'];
/** Verfolgt einen Strahl. Spiegel: 0 = „/“, 1 = „\“. */
export function strahl(m: [number, number][], st: number[], row: number): { path: [number, number][]; end: string; hits: number[] } {
  let x = -1, y = row, dx = 1, dy = 0; const path: [number, number][] = [[x, y]], hits: number[] = [];
  for (let k = 0; k < 60; k++) { x += dx; y += dy; path.push([x, y]); if (x < 0 || y < 0 || x >= PW || y >= PH_) return { path, hits, end: x < 0 ? 'l' + y : x >= PW ? 'r' + y : y < 0 ? 'o' + x : 'u' + x }; const i = m.findIndex(q => q[0] === x && q[1] === y); if (i >= 0) { hits.push(i); [dx, dy] = st[i] ? [dy, dx] : [-dy, -dx]; } }
  return { path, hits, end: 'x' };
}
export const PROW = [1, 2, 3]; const memo: Record<number, Prisma> = {};
export function prisma(d: Diff): Prisma {
  if (memo[d]) return memo[d]; const n = [3, 4, 6, 8, 9][d], r = rng(501 + d * 77);
  for (;;) {
    const m: [number, number][] = []; while (m.length < n) { const q: [number, number] = [Math.floor(r() * PW), Math.floor(r() * PH_)]; if (!m.some(z => z[0] === q[0] && z[1] === q[1])) m.push(q); }
    const sol = m.map(() => Math.floor(r() * 2)); const t = PROW.map(q => strahl(m, sol, q)); if (t.some(q => q.end[0] === 'l' || q.end === 'x' || q.hits.length < (d >= 2 ? 2 : 1)) || new Set(t.flatMap(q => q.hits)).size < n || new Set(t.map(q => q.end)).size < 3) continue;
    let c = 0; for (let k = 0; k < 1 << n && c < 2; k++) { const s = m.map((_, i) => (k >> i) & 1); if (PROW.every((q, i) => strahl(m, s, q).end === t[i].end)) c++; } if (c !== 1) continue;
    const start = sol.map((v, i) => (i % 3 === 2 && n > 4 ? v : 1 - v)); return (memo[d] = { m, sol, start, ziel: t.map(q => q.end) });
  }
}
const g2: PuzzleDef = {
  id: 'g2', level: 2, name: 'Der zerbrochene Regenbogen', place: 'Lichttafel im Westen', view: 'g2', coins: 20, needs: ['g1'], needItems: ['linse'],
  goal: 'Lenke jeden Farbstrahl in den Kristall seiner Farbe.', learn: 'Vorausdenken, wie ein Spiegel mehrere Strahlen zugleich beeinflusst.',
  init: d => ({ s: [...prisma(d).start], linse: false }),
  op(d, op, a, c, df) {
    if (op === 'linse') { if (d.linse) return; if (!c.has('linse')) { c.say(c.has('linsenglas') || c.has('linsenring') ? 'Die Fassung ist leer. Hier gehört eine ganze Linse hinein: Glas und Ring zusammen.' : 'Die Fassung vor dem Prisma ist leer. Ohne Linse fällt kein Strahl auf die Tafel.'); c.sfx('deny'); return; } c.drop('linse'); d.linse = true; c.sfx('click'); c.say('Die Linse sitzt. Ein weißer Strahl zerfällt in drei Farben.'); }
    if (op === 'dreh' && intIn(a, 0, d.s.length - 1)) { d.s[a] = 1 - d.s[a]; c.sfx('click'); } if (!d.linse) return;
    const p = prisma(df); if (PROW.every((q, i) => strahl(p.m, d.s, q).end === p.ziel[i])) return true;
  },
  onSolve(c) { c.doc('ton_edgar'); c.say('Drei Kristalle leuchten auf, und quer durch die Kuppel spannt sich ein Regenbogen.'); c.sfx('chime'); },
  onReset(d, c) { if (d.linse) { const k = c.s.archive.indexOf('linse'); if (k >= 0) c.s.archive.splice(k, 1); c.s.inv.push('linse'); } },
  controls: (d, df) => { const p = prisma(df); return [...(!d.linse ? [{ id: 'l', label: 'Fassung vor dem Prisma', value: 'leer', buttons: [{ label: 'Linse einsetzen', op: 'linse' }] }] : FARBEN.map((f, i) => { const e = strahl(p.m, d.s, PROW[i]).end; return { id: 'f' + i, label: `Strahl ${f}`, value: `endet ${port(e)}, soll ${port(p.ziel[i])}`, buttons: [] }; })), ...d.s.map((v: number, i: number) => ({ id: 's' + i, label: `Spiegel ${i + 1} (Spalte ${p.m[i][0] + 1}, Reihe ${p.m[i][1] + 1})`, value: v ? 'fällt nach rechts ab  \\' : 'steigt nach rechts an  /', buttons: [{ label: 'Drehen', op: 'dreh', a: i }] }))]; },
  status: d => (d.linse ? 'Die Strahlen sind sichtbar.' : 'Noch ohne Linse.'),
  hints: d => ['Zur Linse gehören Glas und Ring. Das Glas liegt im Kiesbett an der Wettermaschine, der Ring bei den Gießkannen. Im Inventar lassen sie sich verbinden.', 'Beginne am Ziel und gehe rückwärts: Aus welcher Richtung muss der Strahl in den Kristall fallen, und welcher Spiegel liegt auf dieser Linie?', 'Stellung der Spiegel: ' + prisma(d).sol.map((v, i) => `${i + 1} ${v ? '\\' : '/'}`).join(', ') + '.'],
  solve: d => [{ t: 'take', id: 'linsenglas' }, { t: 'take', id: 'linsenring' }, { t: 'combine', x: 'linsenglas', y: 'linsenring' }, act('g2', 'linse'), ...prisma(d).sol.flatMap((v, i) => (v !== prisma(d).start[i] ? [act('g2', 'dreh', i)] : []))],
  spec: { clues: 'Tafel mit drei farbigen Kristallen; Strahlen sind sichtbar, sobald die Linse sitzt.', solution: '3, 4, 6, 8 oder 9 Spiegel; die Stellung ist je Schwierigkeitsgrad fest und eindeutig (siehe dritter Tipp im Spiel).', why: 'Ein Spiegel lenkt um 90 Grad um. Mehrere Strahlen teilen sich Spiegel; vom Ziel rückwärts ist jeweils nur eine Stellung möglich.', alt: 'Keine; die Eindeutigkeit wird im Test für alle Grade durch vollständiges Durchzählen geprüft.', errors: 'Falsche Stellungen haben keine Folge, der Strahl zeigt sofort, wohin er läuft.', access: 'Strahlen mit Buchstaben R, G, B und unterschiedlichen Strichmustern; Liste nennt das Ende jedes Strahls in Worten.', coop: 'Jede Person übernimmt eine Farbe.', save: 'Linse eingesetzt, Stellung jedes Spiegels.' },
};
export const port = (e: string) => (e === 'x' ? 'nirgends' : `${{ l: 'links', r: 'rechts', o: 'oben', u: 'unten' }[e[0] as 'l']} ${Number(e.slice(1)) + 1}`);
// ------------------------------------------------------------------ G3 Wurzelnetz
export const BEETE = ['Farn', 'Sumpfschwertlilie', 'Kaktus', 'Orchidee', 'Mimose'];
export const KN: Record<string, [number, number]> = { Q: [3, 0], A: [1, 1], B: [3, 1], C: [5, 1], D: [2, 2], E: [4, 2], b0: [0, 3], b1: [1.5, 3], b2: [3, 3], b3: [4.5, 3], b4: [6, 3] };
export const GR: [string, string][] = [['Q', 'A'], ['Q', 'B'], ['Q', 'C'], ['A', 'b0'], ['A', 'D'], ['B', 'D'], ['B', 'E'], ['C', 'E'], ['C', 'b4'], ['D', 'b1'], ['D', 'b2'], ['E', 'b2'], ['E', 'b3'], ['A', 'b1'], ['C', 'b3']];
const G3: { need: number[]; frei: number[] }[] = [
  { need: [1, 1, 0, 0, 0], frei: [0, 3, 4, 9, 10, 13] }, { need: [0, 2, 0, 0, 0], frei: [0, 1, 3, 4, 5, 9, 10, 13] }, { need: [0, 2, 0, 2, 1], frei: GR.map((_, i) => i).filter(i => i !== 6) }, { need: [1, 2, 0, 2, 0], frei: GR.map((_, i) => i) }, { need: [0, 2, 1, 2, 1], frei: GR.map((_, i) => i) }];
export const g3cfg = (d: Diff) => G3[d];
/** Wasserstand: welche Knoten nass sind und wie viele nasse Wurzeln jedes Beet erreichen. */
export function giess(o: boolean[]): { nass: Set<string>; b: number[]; stau: string[]; leer: number[] } {
  const nass = new Set(['Q']); for (const k of ['A', 'B', 'C', 'D', 'E']) if (GR.some(([f, t], i) => o[i] && t === k && nass.has(f))) nass.add(k);
  return { nass, b: [0, 1, 2, 3, 4].map(i => GR.filter(([f, t], g) => o[g] && t === 'b' + i && nass.has(f)).length), stau: ['A', 'B', 'C', 'D', 'E'].filter(k => nass.has(k) && !GR.some(([f], i) => f === k && o[i])), leer: GR.flatMap(([f], i) => (o[i] && !nass.has(f) ? [i] : [])) };
}
export const strom = (o: boolean[]) => o.filter(Boolean).length;
export function g3sol(d: Diff): number[] { let best: number[] | null = null; const fr = G3[d].frei; for (let k = 0; k < 1 << fr.length; k++) { const o = GR.map(() => false); fr.forEach((g, i) => (o[g] = !!((k >> i) & 1))); if (best && strom(o) >= best.length) continue; const r = giess(o); if (!r.stau.length && !r.leer.length && r.b.every((v, i) => v === G3[d].need[i])) best = GR.flatMap((_, i) => (o[i] ? [i] : [])); } return best!; }
const G3S: Record<number, number[]> = {}; const g3s = (d: Diff) => (G3S[d] ??= g3sol(d));
const wort = ['trocken', 'feucht', 'nass'];
const g3: PuzzleDef = {
  id: 'g3', level: 2, name: 'Das Wurzelnetz', place: 'Glasboden im Südosten', view: 'g3', coins: 20, needs: [],
  goal: 'Leite das Wasser so, dass jede Pflanze genau das Richtige bekommt.', learn: 'Einen Fluss über Verzweigungen planen und Rückstau vermeiden.',
  init: () => ({ o: GR.map(() => false), kanne: null }),
  op(d, op, a, c, df) {
    if (op === 'schieber' && intIn(a, 0, GR.length - 1)) { if (!G3[df].frei.includes(a)) { c.say('Diese Wurzel ist verwachsen. Der Schieber bewegt sich nicht.'); c.sfx('deny'); return; } d.o[a] = !d.o[a]; c.sfx('valve'); }
    if (op === 'kanne' && intIn(a, 0, 4)) { if (!c.has('kanne')) { c.say('Dafür bräuchtest du eine Gießkanne.'); return; } d.kanne = a; c.sfx('valve'); c.say(`Du gießt die Pflanze „${BEETE[a]}“ von Hand. Den Rest muss das Netz schaffen.`); }
    if (op === 'fliess') {
      const r = giess(d.o), n = G3[df].need; const bad = r.b.map((v, i) => (d.kanne === i ? 0 : v - n[i])); c.ev.push({ e: 'wasser', x: r });
      if (r.stau.length) { c.say(`Das Wasser staut sich in ${r.stau.length === 1 ? 'einer Kammer' : r.stau.length + ' Kammern'}, weil dort kein Ausgang offen ist.`); c.sfx('deny'); return; }
      if (bad.every(v => !v)) { if (d.kanne !== null) c.s.puzzles.g3.via = 'kanne'; return true; }
      c.sfx('deny'); c.say(df <= 2 ? bad.map((v, i) => (v ? `${BEETE[i]}: ${v > 0 ? 'zu nass' : 'zu trocken'}` : '')).filter(Boolean).join('. ') + '.' : 'Nicht alle Pflanzen richten sich auf. Du drehst das Wasser wieder ab.');
    }
  },
  onSolve(c) { c.doc('ton_helene2'); c.say('Unter dem Glas füllen sich die Wurzeln mit Licht. Ein Rauschen läuft durch die Gärten.'); c.sfx('steam'); },
  controls: (d, df, s) => [...GR.map(([f, t], i) => ({ i, f, t })).filter(g => G3[df].frei.includes(g.i)).map(g => ({ id: 'w' + g.i, label: `Schieber ${g.i + 1}: ${kn(g.f)} nach ${kn(g.t)}`, value: d.o[g.i] ? 'offen' : 'zu', buttons: [{ label: d.o[g.i] ? 'Schließen' : 'Öffnen', op: 'schieber', a: g.i }] })), ...(s.structure === 'alt' && s.inv.includes('kanne') ? [{ id: 'k', label: 'Mit der Gießkanne von Hand', value: d.kanne === null ? '–' : BEETE[d.kanne], buttons: BEETE.map((b, i) => ({ label: b, op: 'kanne', a: i })) }] : []), { id: 'go', label: 'Quelle', buttons: [{ label: 'Wasser marsch', op: 'fliess' }] }],
  hints: d => ['Edgars Gießbuch steckt im Halter am Glasboden. Es sagt, welche Pflanze trocken, feucht oder nass stehen will. „Nass“ heißt: zwei Wurzeln führen Wasser.', 'Beginne unten bei den Pflanzen, die zwei Zuflüsse brauchen. Schließe alles, was zu trockenen Pflanzen führt. Eine Kammer mit Wasser braucht immer einen Ausgang.', `Offen: Schieber ${g3s(d).map(i => i + 1).join(', ')}. Alle anderen zu.`],
  solve: d => [...g3s(d).map(i => act('g3', 'schieber', i)), act('g3', 'fliess')],
  spec: { clues: 'Gießbuch am Glasboden; Pflanzenschilder; sichtbares Netz mit nummerierten Schiebern.', solution: 'Eine Lösung mit den wenigsten offenen Schiebern nennt der dritte Tipp; gleichwertige Wege sind erlaubt.', why: 'Jede Pflanze zählt die nassen Wurzeln, die sie erreichen. Kammern ohne Ausgang stauen.', alt: 'Mehrere Wege im Netz zählen. In der Spielweise „Alternative Lösungswege“ darf eine Pflanze mit der Gießkanne versorgt werden.', errors: 'Bis „Normal“ steht dabei, welche Pflanze zu nass oder zu trocken ist. Nichts geht ein.', access: 'Schieber nummeriert, Anfang und Ende in Worten; Wasser wird durch Muster und Bewegung gezeigt, nicht nur durch Farbe.', coop: 'Eine Person liest das Gießbuch, die andere stellt Schieber; alle Schieber sind für alle gleich.', save: 'Stellung aller Schieber.' },
};
export const kn = (k: string) => (k === 'Q' ? 'Quelle' : k[0] === 'b' ? BEETE[Number(k[1])] : 'Kammer ' + k);
// ------------------------------------------------------------------ G4 Wandernde Schatten
export const SCH = [{ n: 'Fisch', z: 0, h: 1 }, { n: 'Blatt', z: 1, h: 2 }, { n: 'Krone', z: 2, h: 4 }, { n: 'Mond', z: 4, h: 1 }, { n: 'Stern', z: 5, h: 3 }]; export const HOEHE = ['am Horizont', 'niedrig', 'halbhoch', 'hoch', 'im Zenit'];
const G4N = [1, 2, 3, 4, 5]; export const g4ziel = (d: Diff) => [[4], [4, 0], [4, 0, 2], [4, 0, 2, 3], [4, 0, 2, 3, 1]][d];
const g4: PuzzleDef = {
  id: 'g4', level: 2, name: 'Die wandernden Schatten', place: 'Künstliche Sonne im Osten', view: 'g4', coins: 20, needs: ['g1'],
  goal: 'Finde die Sonnenstände, bei denen der Schatten der Skulptur zu einem Zeichen wird.', learn: 'Räumlich denken: Dasselbe Ding wirft je nach Licht ein anderes Bild.',
  init: () => ({ z: 3, h: 2, f: [] as number[] }),
  op(d, op, a, c, df) {
    if (op === 'tag') { d.z = mod(d.z + Math.sign(a), 6); c.sfx('gear'); } if (op === 'hoehe') { d.h = Math.min(4, Math.max(0, d.h + Math.sign(a))); c.sfx('gear'); }
    if (op === 'merken') { const i = SCH.findIndex(q => q.z === d.z && q.h === d.h); if (i < 0 || !g4ziel(df).includes(i)) { c.say(i >= 0 ? `Ein ${SCH[i].n}. Dieses Zeichen ist auf der Messingtafel schon graviert.` : 'Der Schatten ergibt noch kein klares Bild.'); c.sfx('deny'); return; } if (d.f.includes(i)) { c.say('Dieses Zeichen ist schon festgehalten.'); return; } d.f.push(i); c.sfx('click'); if (d.f.length === G4N[df]) return true; c.say(`Festgehalten: ${SCH[i].n} bei ${ZEIT[d.z]}. Es fehlen noch ${G4N[df] - d.f.length}.`); }
  },
  onSolve(c) { c.doc('schattentafel'); c.say('Die Messingtafel ist vollständig. Zu jedem Zeichen gehört eine Tageszeit.'); c.sfx('chime'); },
  controls: d => [{ id: 'z', label: 'Tageszeit der Sonne', value: ZEIT[d.z], buttons: [{ label: 'Früher', op: 'tag', a: -1 }, { label: 'Später', op: 'tag', a: 1 }] }, { id: 'h', label: 'Höhe der Sonne', value: HOEHE[d.h], buttons: [{ label: 'Tiefer', op: 'hoehe', a: -1 }, { label: 'Höher', op: 'hoehe', a: 1 }] }, { id: 'm', label: 'Schatten', value: schattenWort(d.z, d.h), buttons: [{ label: 'Festhalten', op: 'merken' }] }],
  status: d => `Schatten: ${schattenWort(d.z, d.h)}. Festgehalten: ${d.f.map((i: number) => SCH[i].n).join(', ') || 'noch nichts'}.`,
  hints: d => ['Das Gedicht am Sockel beschreibt Zeichen, Tageszeit und Höhe. Der Schatten auf der hellen Wand zeigt sofort, was sich ändert.', 'Stelle zuerst die Tageszeit ein, die zum Gedicht passt, und bewege dann nur noch die Höhe. Wird das Bild schmaler und klarer, bist du nah dran.', g4ziel(d).map(i => `${SCH[i].n}: ${ZEIT[SCH[i].z]}, ${HOEHE[SCH[i].h]}`).join('. ') + '. Jeweils „Festhalten“.'],
  solve: d => { let z = 3, h = 2; return g4ziel(d).flatMap(i => { const q = SCH[i], k = ringStep(z, q.z, 6), v = q.h - h; z = q.z; h = q.h; return [...rep(Math.abs(k), act('g4', 'tag', Math.sign(k))), ...rep(Math.abs(v), act('g4', 'hoehe', Math.sign(v))), act('g4', 'merken')]; }); },
  spec: { clues: 'Gedicht am Sockel der Skulptur; der Schatten selbst reagiert auf jede Bewegung.', solution: 'Stern: Nacht, hoch. Fisch: Morgendämmerung, niedrig. Krone: Mittag, im Zenit. Mond: Abendrot, niedrig. Blatt: Vormittag, halbhoch. Je Grad 1 bis 5 davon, in beliebiger Reihenfolge.', why: 'Die Skulptur besteht aus Drähten, die nur aus einer Richtung ein Bild ergeben. Der Schatten wird wirklich aus dem Sonnenstand berechnet.', alt: 'Auch ohne Gedicht durch Beobachten lösbar: Es gibt 30 Sonnenstände.', errors: '„Festhalten“ bei unklarem Bild hat keine Folge.', access: 'Die Liste nennt in Worten, was der Schatten zeigt.', coop: 'Eine Person bewegt die Sonne, die andere beobachtet die Wand.', save: 'Sonnenstand und festgehaltene Zeichen.' },
};
export function schattenWort(z: number, h: number) { const i = SCH.findIndex(q => q.z === z && q.h === h); if (i >= 0) return 'klares Bild: ' + SCH[i].n; const j = SCH.find(q => q.z === z && Math.abs(q.h - h) === 1); return j ? 'verzerrt, fast ein Bild' : 'wirre Linien'; }
// ------------------------------------------------------------------ G5 Sprache der Blätter
export const WORTE = ['Licht', 'Wasser', 'Wurzel', 'Ruhe', 'Wind', 'Dank']; /** Wort → Pflanze auf dem Tisch */ export const PFL = [4, 1, 3, 0, 5, 2];
/** Blattstellung der sechs Pflanzen, vier Blätter: 1 oben, 0 waagerecht, -1 unten */ export const GESTE = [[-1, -1, -1, -1], [1, -1, 1, -1], [1, 0, 0, 1], [-1, 0, 0, -1], [1, 1, 1, 1], [0, 1, -1, 0]];
export const g5satz = (d: Diff) => [[0, 1], [0, 1, 3], [1, 0, 2, 3], [1, 0, 2, 3, 5], [5, 3, 2, 0, 1]][d];
const g5: PuzzleDef = {
  id: 'g5', level: 2, name: 'Die Sprache der Blätter', place: 'Tisch der Mimosen im Nordwesten', view: 'g5', coins: 20, needs: ['g3'],
  goal: 'Begrüße die Mutterpflanze in ihrer eigenen Sprache.', learn: 'Eine unbekannte Sprache aus Beispielen erschließen.',
  init: () => ({ f: [] as number[] }),
  op(d, op, a, c, df) {
    if (op === 'leer') { d.f = []; c.sfx('click'); }
    if (op === 'beruehr' && intIn(a, 0, 5)) { d.f.push(a); c.sfx('take'); c.ev.push({ e: 'blatt', n: a }); const w = g5satz(df).map(i => PFL[i]); if (d.f.length < w.length) return; if (w.every((x, i) => x === d.f[i])) return true; const k = d.f.filter((x: number, i: number) => x === w[i]).length; d.f = []; c.sfx('deny'); c.say(df <= 2 ? `Die Mutterpflanze legt den Kopf schief. ${k} von ${w.length} Zeichen hat sie verstanden.` : 'Die Mutterpflanze legt den Kopf schief und wartet.'); }
  },
  onSolve(c) { c.s.flags.herbar = true; c.doc('foto_edgar'); c.say('Die Mutterpflanze hebt alle Blätter auf einmal. Hinter dir raschelt Efeu: Eine Tür wird frei.'); c.sfx('chime'); },
  controls: d => [{ id: 's', label: 'Bisher berührt', value: d.f.map((i: number) => i + 1).join(' – ') || '–', buttons: [{ label: 'Von vorn', op: 'leer' }] }, ...GESTE.map((g, i) => ({ id: 'p' + i, label: `Pflanze ${i + 1}: Blätter ${g.map(v => (v > 0 ? 'oben' : v < 0 ? 'unten' : 'waagerecht')).join(', ')}`, buttons: [{ label: 'Berühren', op: 'beruehr', a: i }] }))],
  hints: d => ['Neben dem Tisch liegt das Blattbuch mit Edgars Beobachtungen. Der Morgengruß steht in seinem Brief auf der Steinbank.', 'Suche Zeilen, die ein Wort gemeinsam haben. Das Zeichen, das in beiden vorkommt, gehört zu diesem Wort.', `Berühre die Pflanzen ${g5satz(d).map(i => PFL[i] + 1).join(', ')} (${g5satz(d).map(i => WORTE[i]).join(', ')}).`],
  solve: d => g5satz(d).map(i => act('g5', 'beruehr', PFL[i])),
  spec: { clues: 'Blattbuch mit Beobachtungen, Morgengruß in Edgars Brief.', solution: 'Licht = Pflanze 5, Wasser = 2, Wurzel = 4, Ruhe = 1, Wind = 6, Dank = 3. Normal: Wasser, Licht, Wurzel, Ruhe. Experte: dazu Dank. Meister: derselbe Gruß von hinten, mit Licht vor Wasser am Ende.', why: 'Je zwei Beobachtungen teilen genau ein Wort und genau ein Zeichen.', alt: 'Keine; die Zuordnung ist eindeutig (Test zählt alle Zuordnungen durch).', errors: 'Nach einem falschen Gruß beginnt man neu; bis „Normal“ wird die Zahl verstandener Zeichen genannt.', access: 'Blattstellungen stehen in Worten in der Liste und im Blattbuch.', coop: 'Eine Person liest vor, die andere berührt die Pflanzen.', save: 'Bisher berührte Pflanzen.' },
};
// ------------------------------------------------------------------ G6 Wettermaschine
export const WETTER = ['Nebel', 'Regen', 'Sonne', 'Wind']; export interface W { f: number; w: number; klar: boolean }
export const G6: { f: number; w: number; max: number; folge: boolean }[] = [{ f: 2, w: 2, max: 9, folge: false }, { f: 2, w: 4, max: 8, folge: false }, { f: 3, w: 4, max: 8, folge: false }, { f: 4, w: 4, max: 8, folge: true }, { f: 5, w: 3, max: 8, folge: true }];
export function wetter(z: W, k: number): W { const n = { ...z }; if (k === 0) { n.f += 1; n.klar = false; } if (k === 1) { n.f += 2; n.w -= 1; } if (k === 2) { n.w += 2; n.f -= 1; } if (k === 3) { n.f -= 1; n.klar = true; } n.f = Math.max(0, n.f); n.w = Math.max(0, n.w); return n; }
export const W0: W = { f: 0, w: 1, klar: false };
export function g6plan(d: Diff): number[] | null { const z = G6[d]; let q: { s: W; p: number[] }[] = [{ s: W0, p: [] }]; const seen = new Set<string>(); for (let k = 0; k <= z.max; k++) { const nx: typeof q = []; for (const e of q) { if (e.s.f === z.f && e.s.w === z.w && e.s.klar) return e.p; for (let o = 0; o < 4; o++) { if (z.folge && e.p.at(-1) === o) continue; const s = wetter(e.s, o); if (s.f > 6 || s.w > 6) continue; const key = `${s.f},${s.w},${s.klar},${z.folge ? o : ''}`; if (!seen.has(key)) { seen.add(key); nx.push({ s, p: [...e.p, o] }); } } } q = nx; } return null; }
const g6: PuzzleDef = {
  id: 'g6', level: 2, name: 'Die Wettermaschine', place: 'Wettermaschine im Nordosten', view: 'g6', coins: 30, needs: ['g3'],
  goal: 'Erzeuge das Blühwetter für die Blume aus Glas.', learn: 'Wechselwirkungen verstehen und eine Folge von Schritten planen.',
  init: () => ({ ...W0, p: [] as number[] }),
  op(d, op, a, c, df) {
    const z = G6[df]; const leer = () => { Object.assign(d, W0); d.p = []; }; if (op === 'leer') { leer(); c.sfx('steam'); }
    if (op === 'wetter' && intIn(a, 0, 3)) {
      if (z.folge && d.p.at(-1) === a) { c.say(`Zweimal hintereinander ${WETTER[a]}? Das Getriebe sperrt.`); c.sfx('deny'); return; }
      const n = wetter({ f: d.f, w: d.w, klar: d.klar }, a); d.p.push(a); c.ev.push({ e: 'wetter', n: a }); c.sfx(['steam', 'valve', 'chime', 'whoosh'][a]);
      if (n.f > 6 || n.w > 6) { leer(); c.say(n.f > 6 ? 'Die Kuppel beschlägt völlig, das Überlaufventil öffnet. Die Maschine beginnt von vorn.' : 'Zu heiß! Die Lüftungsklappen springen auf. Die Maschine beginnt von vorn.'); return; }
      Object.assign(d, n); if (d.f === z.f && d.w === z.w && d.klar) return true; if (d.p.length >= z.max) { leer(); c.say('Der Wettertag ist um, ehe es gestimmt hat. Die Maschine stellt sich zurück.'); }
    }
  },
  onSolve(c) { c.s.flags.bluehwetter = true; c.doc('ton_jonas2'); c.doc('foto_garten'); c.say('Die Luft wird weich und klar. Genau so roch es hier, als noch jemand da war.'); },
  controls: (d, df) => [{ id: 'z', label: 'Anzeige', value: `Feuchte ${d.f} von 6, Wärme ${d.w} von 6, Luft ${d.klar ? 'klar' : 'trüb'}. Stunde ${d.p.length} von ${G6[df].max}`, buttons: [{ label: 'Zurücksetzen', op: 'leer' }] }, ...WETTER.map((w, i) => ({ id: 'w' + i, label: w, value: ['Feuchte +1, Luft trüb', 'Feuchte +2, Wärme −1', 'Wärme +2, Feuchte −1', 'Feuchte −1, Luft klar'][i], buttons: [{ label: 'Eine Stunde', op: 'wetter', a: i }] }))],
  hints: d => ['Edgars Wetterbuch hängt an der Maschine. Dort steht das Blühwetter und was jeder Hebel bewirkt.', `Gesucht sind Feuchte ${G6[d].f}, Wärme ${G6[d].w} und klare Luft. Nur der Wind klärt die Luft, und er trocknet. Fang mit dem an, was viel verändert.`, 'Eine Folge, die stimmt: ' + g6plan(d)!.map(i => WETTER[i]).join(', ') + '.'],
  solve: d => g6plan(d)!.map(k => act('g6', 'wetter', k)),
  spec: { clues: 'Wetterbuch an der Maschine, zwei Zeigerinstrumente, sichtbare Wirkung in der Kuppel.', solution: 'Zielwerte Feuchte/Wärme: 2/2, 2/4, 3/4, 4/4, 5/3, dazu klare Luft. Eine kürzeste Folge steht im dritten Tipp.', why: 'Jeder Hebel ändert zwei Größen. Die Reihenfolge zählt, weil Werte nicht unter null und nicht über sechs dürfen und die Luft zuletzt klar sein muss.', alt: 'Jede Folge, die das Ziel in der erlaubten Stundenzahl erreicht, gilt.', errors: 'Bei Überlauf oder abgelaufener Zeit beginnt die Maschine von vorn; nichts geht verloren.', access: 'Zahlenwerte in Worten; Nebel lässt sich über „Weniger Bewegung“ dämpfen.', coop: 'Mehrere Personen können die Hebel bedienen, die Maschine zählt gemeinsam.', save: 'Werte, bisherige Folge.' },
};
// ------------------------------------------------------------------ G7 Verborgenes Herbarium
export interface Pf { blatt: 'oval' | 'herz' | 'lanze' | 'fieder' | 'zacken'; bl: string; wurzel: 'Pfahlwurzel' | 'Büschelwurzel' | 'Knolle'; n: number }
export const ARTEN = ['Helenenfarn', 'Tiefenlilie', 'Laternenkraut', 'Stille Minze', 'Brehms Nelke', 'Wanderefeu'];
/** Bögen in der Reihenfolge an der Wand; art = Lösung */
export const BOGEN: (Pf & { art: number })[] = [{ blatt: 'zacken', bl: 'weiß', wurzel: 'Büschelwurzel', n: 6, art: 3 }, { blatt: 'fieder', bl: '', wurzel: 'Büschelwurzel', n: 9, art: 0 }, { blatt: 'lanze', bl: 'rosa', wurzel: 'Knolle', n: 3, art: 1 }, { blatt: 'oval', bl: 'orange', wurzel: 'Knolle', n: 5, art: 2 }, { blatt: 'lanze', bl: 'rot', wurzel: 'Pfahlwurzel', n: 6, art: 4 }, { blatt: 'herz', bl: '', wurzel: 'Pfahlwurzel', n: 7, art: 5 }];
const G7N = [3, 4, 5, 6, 6]; type Cl = { t: string; ok: (p: Pf, n: number) => boolean };
/** Katalogeinträge: Text und dieselbe Aussage als prüfbare Bedingung. */
export const KATALOG: Record<number, Cl[]> = {
  0: [{ t: 'blüht nie; Blätter gefiedert wie ein Kamm', ok: p => !p.bl && p.blatt === 'fieder' }, { t: 'blüht nie; Büschelwurzel', ok: p => !p.bl && p.wurzel === 'Büschelwurzel' }],
  1: [{ t: 'drei schmale Blätter und eine rosa Blüte', ok: p => p.n === 3 && p.bl === 'rosa' }, { t: 'schmale Blätter, darunter eine Knolle', ok: p => p.blatt === 'lanze' && p.wurzel === 'Knolle' }],
  2: [{ t: 'orangefarbene Blüte, leuchtet im Dunkeln nach', ok: p => p.bl === 'orange' }, { t: 'speichert Licht in einer Knolle; die Blätter sind breit, nicht schmal', ok: p => p.wurzel === 'Knolle' && p.blatt !== 'lanze' }],
  3: [{ t: 'gezackte Blätter, weiße Blüten', ok: p => p.blatt === 'zacken' && p.bl === 'weiß' }, { t: 'Büschelwurzel wie der Helenenfarn, aber sie blüht', ok: p => p.wurzel === 'Büschelwurzel' && !!p.bl }],
  4: [{ t: 'rote Blüte, so aufrecht wie ihr Namensgeber', ok: p => p.bl === 'rot' }, { t: 'Pfahlwurzel; trägt stets eine Blüte am Revers', ok: p => p.wurzel === 'Pfahlwurzel' && !!p.bl }],
  5: [{ t: 'herzförmige Blätter, keine Blüte', ok: p => p.blatt === 'herz' && !p.bl }, { t: 'Pfahlwurzel; vom Blühen hält er nichts', ok: p => p.wurzel === 'Pfahlwurzel' && !p.bl }],
};
export const g7lsg = (d: Diff) => BOGEN.slice(0, G7N[d]).map(b => b.art);
const g7: PuzzleDef = {
  id: 'g7', level: 2, name: 'Das verborgene Herbarium', place: 'Gartenhaus hinter dem Efeu', view: 'g7', coins: 30, needs: ['g5'],
  goal: 'Gib jedem gepressten Bogen seinen Namen zurück.', learn: 'Merkmale genau beobachten und mit einem Katalog vergleichen.',
  init: d => ({ a: Array(G7N[d]).fill(-1) }),
  op(d, op, a, c, df) {
    if (op === 'name' && intIn(a?.[0], 0, d.a.length - 1)) { d.a[a[0]] = mod(d.a[a[0]] + 1 + Math.sign(a[1]), 7) - 1; c.sfx('page'); }
    if (op === 'pruefen') { const w = g7lsg(df), k = d.a.filter((x: number, i: number) => x === w[i]).length; if (k === w.length) return true; c.sfx('deny'); c.say(d.a.includes(-1) ? 'Noch trägt nicht jeder Bogen einen Namen.' : df <= 2 ? `${k} von ${w.length} Namen stimmen.` : 'Der Riegel des Samenschranks bleibt zu. Mindestens ein Name stimmt nicht.'); }
  },
  onSolve(c) { c.give('samen'); c.doc('brief_clara'); c.say('Der Samenschrank springt auf. Ein einziges Fach ist gefüllt: ein Samen, klar wie Glas.'); c.sfx('unlock'); },
  controls: (d, df) => [...d.a.map((x: number, i: number) => ({ id: 'b' + i, label: `Bogen ${i + 1}: ${bogenText(BOGEN[i])}`, value: x < 0 ? 'ohne Namen' : ARTEN[x], buttons: [{ label: 'Zurück', op: 'name', a: [i, -1] }, { label: 'Weiter', op: 'name', a: [i, 1] }] })), { id: 'go', label: `Samenschrank (${G7N[df]} Bögen)`, buttons: [{ label: 'Riegel drehen', op: 'pruefen' }] }],
  hints: d => ['Der Katalog liegt aufgeschlagen auf dem Tisch. Achte bei jedem Bogen auf drei Dinge: Blattform, Blüte und Wurzel.', 'Beginne mit den Pflanzen ohne Blüte. Es gibt höchstens zwei, und ihre Wurzeln unterscheiden sich.', g7lsg(d).map((x, i) => `Bogen ${i + 1}: ${ARTEN[x]}`).join('. ') + '.'],
  solve: d => [...g7lsg(d).flatMap((x, i) => { const k = ringStep(0, x + 1, 7); return rep(Math.abs(k), act('g7', 'name', [i, Math.sign(k)])); }), act('g7', 'pruefen')],
  spec: { clues: 'Katalog auf dem Tisch, Zeichnung jedes Bogens mit Blatt, Blüte und Wurzel.', solution: 'Bogen 1 Stille Minze, 2 Helenenfarn, 3 Tiefenlilie, 4 Laternenkraut, 5 Brehms Nelke, 6 Wanderefeu (je Grad die ersten 3 bis 6).', why: 'Jeder Katalogeintrag trifft auf genau einen Bogen zu.', alt: 'Ausschlussverfahren; der letzte Name ergibt sich.', errors: 'Bis „Normal“ nennt der Schrank die Zahl richtiger Namen.', access: 'Jeder Bogen ist in Worten beschrieben, Farben werden ausgeschrieben.', coop: 'Eine Person liest den Katalog, die andere beschreibt die Bögen.', save: 'Name an jedem Bogen.' },
};
export const bogenText = (b: Pf) => `${b.n} ${{ oval: 'ovale', herz: 'herzförmige', lanze: 'schmale', fieder: 'gefiederte', zacken: 'gezackte' }[b.blatt]} Blätter, ${b.bl ? 'Blüte ' + b.bl : 'keine Blüte'}, ${b.wurzel}`;
// ------------------------------------------------------------------ G8 Blume aus Glas
export const GLAS = ['blau', 'orange', 'rosa', 'gelb', 'weiß']; export const BLATTZ = [2, 0, 4, 1, 3]; // Zeichen (Index in SCH) je Glasblatt
export const farbeZu = (sch: number) => GLAS.indexOf(BLUMEN.find(b => b.z === SCH[sch].z)!.f); export const g8sol = BLATTZ.map(farbeZu); const G8F = [3, 4, 5, 5, 5];
export const g8folge = BLATTZ.map((s, i) => ({ i, z: SCH[s].z })).sort((a, b) => a.z - b.z).map(q => q.i);
const g8: PuzzleDef = {
  id: 'g8', level: 2, name: 'Die Blume aus Glas', place: 'Wasserbecken in der Mitte', view: 'g8', coins: 50, needs: ['g1', 'g2', 'g3', 'g4', 'g5', 'g6', 'g7'], needItems: ['samen'],
  goal: 'Lass die gläserne Blume aufblühen.', learn: 'Alles verbinden: Zeichen, Tageszeiten und Farben.',
  init: d => ({ f: BLATTZ.map((_, i) => (i < G8F[d] ? 4 - i === g8sol[i] ? (g8sol[i] + 2) % 5 : 4 - i : g8sol[i])), samen: false, folge: [] as number[] }),
  op(d, op, a, c, df) {
    if (op === 'samen') { if (d.samen) return; if (!c.has('samen')) { c.say('Im Herzen der Blume ist eine kleine Mulde. Etwas fehlt.'); return; } c.drop('samen'); d.samen = true; c.sfx('chime'); c.say('Der gläserne Samen sinkt ein und beginnt zu schimmern.'); }
    if (op === 'farbe' && intIn(a, 0, 4)) { if (a >= G8F[df]) { c.say('Dieses Blatt trägt schon die richtige Farbe und lässt sich nicht drehen.'); return; } d.f[a] = mod(d.f[a] + 1, 5); d.folge = []; c.sfx('click'); }
    const ok = () => { if (!d.samen) { c.say('Die Blume zittert, aber ihr Herz ist leer.'); c.sfx('deny'); return false; } const k = d.f.filter((x: number, i: number) => x === g8sol[i]).length; if (k < 5) { d.folge = []; c.sfx('deny'); c.say(df <= 2 ? `${k} von 5 Blättern tragen die richtige Farbe.` : 'Das Licht läuft durch die Blätter und erlischt.'); return false; } return true; };
    if (op === 'licht' && df < 3) return ok();
    if (op === 'licht' && df >= 3) { c.say('Der Hebel ist ausgehängt. Daneben steht: „Wecke sie, wie der Tag vergeht.“'); }
    if (op === 'wecken' && intIn(a, 0, 4) && df >= 3) { if (!ok()) return; if (g8folge[d.folge.length] !== a) { d.folge = []; c.sfx('deny'); c.say('Die Blätter werden wieder dunkel. Sie wollen in der Reihenfolge des Tages geweckt werden.'); return; } d.folge.push(a); c.sfx('chime'); return d.folge.length === 5; }
  },
  onSolve(c) { c.s.flags.garten = true; c.ev.push({ e: 'transform' }); },
  onReset(d, c) { if (d.samen) { const k = c.s.archive.indexOf('samen'); if (k >= 0) c.s.archive.splice(k, 1); c.s.inv.push('samen'); } },
  controls: (d, df) => [{ id: 's', label: 'Herz der Blume', value: d.samen ? 'Samen eingesetzt' : 'leer', buttons: [{ label: 'Samen einsetzen', op: 'samen', off: d.samen }] }, ...d.f.map((x: number, i: number) => ({ id: 'f' + i, label: `Blatt ${i + 1}, Zeichen ${SCH[BLATTZ[i]].n}`, value: GLAS[x] + (d.folge.includes(i) ? ', wach' : ''), buttons: [{ label: 'Farbe wechseln', op: 'farbe', a: i, off: i >= G8F[df] }, ...(df >= 3 ? [{ label: 'Wecken', op: 'wecken', a: i }] : [])] })), ...(df < 3 ? [{ id: 'go', label: 'Lichthebel', buttons: [{ label: 'Ziehen', op: 'licht' }] }] : [])],
  hints: d => ['Setze den Samen aus dem Herbarium ein. Auf jedem Blatt ist ein Zeichen graviert. Die Schattentafel und das Bild der Blumenuhr im Tagebuch gehören zusammen.', 'Vom Zeichen zur Tageszeit führt die Schattentafel. Von der Tageszeit zur Farbe führt die Blume, die dann aufgeht.', BLATTZ.map((s, i) => `${SCH[s].n}: ${GLAS[g8sol[i]]}`).join(', ') + (d >= 3 ? '. Wecken in der Folge ' + g8folge.map(i => SCH[BLATTZ[i]].n).join(', ') + '.' : '. Dann den Lichthebel ziehen.')],
  solve: (d, s) => { const cur = s.puzzles.g8?.d.f ?? g8.init(d, s).f; return [act('g8', 'samen'), ...g8sol.flatMap((x, i) => (i < G8F[d] ? rep(mod(x - cur[i], 5), act('g8', 'farbe', i)) : [])), ...(d >= 3 ? g8folge.map(i => act('g8', 'wecken', i)) : [act('g8', 'licht')])]; },
  spec: { clues: 'Schattentafel (aus „Die wandernden Schatten“), Bild der Blumenuhr (aus „Die schlafenden Blüten“), Brief der Gründerin am Becken.', solution: 'Krone rosa, Fisch blau, Stern weiß, Blatt orange, Mond gelb. Ab Experte in der Reihenfolge des Tages wecken: Fisch, Blatt, Krone, Mond, Stern.', why: 'Zeichen → Tageszeit (Schatten) → Blume, die dann aufgeht → ihre Farbe.', alt: 'Bis „Normal“ hilft die Zahl richtiger Blätter beim Eingrenzen.', errors: 'Falsche Farben löschen nichts; ab Experte beginnt nur die Weckfolge neu.', access: 'Farben stehen als Wort am Blatt; Zeichen zusätzlich benannt.', coop: 'Jede Person kann ein Blatt übernehmen.', save: 'Farben, Samen, Weckfolge.' },
};
void perms;
register({
  n: 2, key: 'level2', name: 'Die Gärten des ewigen Lichts', sub: 'Level 2', intro: intro2, outro: outro2, fragment: 'licht', goal: 'Die Blume aus Glas zum Blühen bringen.', voice: ARCHIV2, choice: CHOICE2, music: 'garten',
  puzzles: [g1, g2, g3, g4, g5, g6, g7, g8], docs: docs2,
  items: [
    { id: 'linsenglas', level: 2, name: 'Linsenglas', text: 'Ein geschliffenes Glas, an einer Stelle matt gerieben vom Kies.', model: 'linsenglas', scale: 7 }, { id: 'linsenring', level: 2, name: 'Messingring', text: 'Ein Ring mit feiner Nut. Etwas Rundes gehört hinein.', model: 'linsenring', scale: 7 },
    { id: 'linse', level: 2, name: 'Linse', text: 'Glas und Ring, wieder vereint.', model: 'linse', scale: 7, detail: 'Am Rand graviert: „Vorsicht, enthält alle Farben. E. L.“' },
    { id: 'kanne', level: 2, name: 'Gießkanne', text: 'Halb voll. Edgar hat „für Notfälle und für die Seele“ auf den Griff geschrieben.', model: 'kanne', scale: 2.4 },
    { id: 'samen', level: 2, name: 'Gläserner Samen', text: 'Er ist kühl und schwerer, als er aussieht. Innen bewegt sich ein Lichtpunkt.', model: 'samen', scale: 9 },
    { id: 'biene', level: 2, name: 'Messingbiene', text: 'Eine Biene aus Messing mit Flügeln aus Glimmer. Sie summt, wenn man sie ans Ohr hält.', model: 'biene', scale: 9, detail: 'Unter dem Flügel steht: „Nr. 12, die Faule“.' },
  ],
  combos: [{ x: 'linsenglas', y: 'linsenring', out: 'linse', text: 'Das Glas rastet in der Nut ein: eine vollständige Linse.' }],
  secrets: [
    { id: 's2_bienen', level: 2, name: 'Die zwölfte Biene', where: 'Bienenkorb zwischen Blumenuhr und Lichttafel: Klopfe an den Korb.', text: 'Der Korb brummt. Eine einzelne Messingbiene krabbelt heraus und bleibt auf deiner Hand sitzen.', give: ['biene'] },
    { id: 's2_fels', level: 2, name: 'Hinter dem Wasserfall', where: 'Felswand im Norden: ein flacher Stein mit Moos in Form eines Herzens.', text: 'Der Stein lässt sich herausziehen. Dahinter steckt, in Wachstuch gewickelt, ein Brief.', doc: 'helene_geheim2' },
    { id: 's2_teich', level: 2, name: 'Die Münzen im Teich', where: 'Wasserbecken in der Mitte: eine Platte am Beckenrand mit eingeritztem Fisch.', text: 'Unter der Platte liegt ein Glas voller Zettel. Auf jedem steht ein Wunsch.', doc: 'wuensche' },
  ],
  pickups: { linsenglas: { item: 'linsenglas' }, linsenring: { item: 'linsenring' }, kanne: { item: 'kanne', cond: s => s.structure === 'alt', text: 'Eine volle Gießkanne. Im Augenblick übernimmt das Wurzelnetz das Gießen.' } },
  doors: [{ id: 'herbar', name: 'Gartenhaus', open: s => !!s.flags.herbar || (s.structure !== 'guided' && done(s, 'g5')), why: 'Dichter Efeu hält die Tür fest. Er wächst aus dem Topf der Mutterpflanze.' }],
  objective(s) {
    if (s.levelsDone.includes(2)) return 'Die Gärten blühen.'; if (done(s, 'g8')) return 'Geh über die gläserne Brücke zum Aufzug.';
    for (const [i, t] of [['g1', 'Wecke die schlafenden Blüten im Südwesten.'], ['g3', 'Leite Wasser durch das Wurzelnetz im Südosten.'], ['g2', 'Setze an der Lichttafel den Regenbogen zusammen.'], ['g4', 'Lass die künstliche Sonne im Osten wandern.'], ['g5', 'Begrüße die Mutterpflanze im Nordwesten.'], ['g6', 'Erzeuge Blühwetter an der Wettermaschine.'], ['g7', 'Ordne das Herbarium im Gartenhaus.'], ['g8', 'Lass die Blume aus Glas erblühen.']]) if (!done(s, i)) return t; return '';
  },
});
export { g1, g2, g3, g4, g5, g6, g7, g8 }; void guided; export type { Action };
