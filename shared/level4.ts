import { register, mod, type PuzzleDef, type Diff } from './core';
import { act, rep, isDone as done, intIn, ringStep } from './kit';
import { docs4, intro4, outro4, ARCHIV4, CHOICE4 } from './content4';
// ------------------------------------------------------------------ O1 Verschobene Sternbilder
/** Das Sternbild „Der Wal“ auf einem Raster von 12 × 8 Feldern (x nach rechts, y nach unten). */
export const STERNE: [number, number][] = [[1, 4], [2, 3], [4, 1], [7, 1], [9, 3], [11, 1], [11, 4], [7, 5], [4, 6], [5, 7]];
export const LINIEN = [[0, 2], [2, 3], [3, 4], [4, 5], [4, 6], [4, 7], [7, 8], [8, 0], [8, 9]];
export const PLATTEN = [{ n: 'Auge', s: [1, 2] }, { n: 'Fluke', s: [5, 6] }, { n: 'Flosse', s: [9, 8] }, { n: 'Rücken', s: [3, 4] }]; export const O1N = [2, 3, 3, 4, 4]; const O1V: [number, number][] = [[2, -1], [-2, 2], [1, -2], [-1, 1]];
export const feld = (x: number, y: number) => 'ABCDEFGHIJKL'[x] + (y + 1);
/** Lage aller Sterne einer Platte nach Verschiebung v und (f) Wenden um die eigene Mitte. */
export const plattenSterne = (i: number, v: [number, number], f: boolean): [number, number][] => { const s = PLATTEN[i].s.map(k => STERNE[k]), m = s.reduce((a, q) => a + q[0], 0); return s.map(q => [(f ? m - q[0] : q[0]) + v[0], q[1] + v[1]]); };
const o1: PuzzleDef = {
  id: 'o1', level: 4, name: 'Die verschobenen Sternbilder', place: 'Kartentisch unter der Kuppel', view: 'o1', coins: 10, needs: [],
  goal: 'Schiebe die Glasplatten, bis das Sternbild des Wals entsteht.', learn: 'Teilbilder auf mehreren Ebenen zu einem Ganzen zusammendenken.',
  init: d => ({ v: O1V.slice(0, O1N[d]).map(q => [...q]), f: Array.from({ length: O1N[d] }, (_, i) => d === 4 && i === 0) }),
  op(d, op, a, c, df) {
    if (op === 'schieb' && Array.isArray(a) && intIn(a[0], 0, d.v.length - 1) && intIn(a[1], -1, 1) && intIn(a[2], -1, 1)) { const v: [number, number] = [d.v[a[0]][0] + a[1], d.v[a[0]][1] + a[2]]; if (plattenSterne(a[0], v, d.f[a[0]]).some(([x, y]) => x < 0 || x > 11 || y < 0 || y > 7)) { c.say('Weiter lässt der Messingrahmen die Platte nicht.'); return; } d.v[a[0]] = v; c.sfx('glass'); }
    if (op === 'wende' && intIn(a, 0, d.v.length - 1)) { if (df < 4) { c.say('Alle Platten liegen richtig herum.'); return; } d.f[a] = !d.f[a]; c.sfx('glass'); }
    if (op === 'schieb' || op === 'wende') return d.v.every((v: number[], i: number) => !v[0] && !v[1] && !d.f[i]);
  },
  onSolve(c) { c.say('Die Sterne rasten ein, und goldene Linien laufen von einem zum nächsten. Über dem Tisch schwimmt ein Wal aus Licht.'); c.sfx('chime'); },
  controls: (d, df) => d.v.map((v: [number, number], i: number) => { const s = plattenSterne(i, v, d.f[i]); return { id: 'p' + i, label: `Platte ${i + 1}, Leitstern „${PLATTEN[i].n}“`, value: `Leitstern auf ${feld(...s[0])}, zweiter Stern auf ${feld(...s[1])}`, buttons: [{ label: 'Links', op: 'schieb', a: [i, -1, 0] }, { label: 'Rechts', op: 'schieb', a: [i, 1, 0] }, { label: 'Hoch', op: 'schieb', a: [i, 0, -1] }, { label: 'Runter', op: 'schieb', a: [i, 0, 1] }, ...(df === 4 ? [{ label: 'Wenden', op: 'wende', a: i }] : [])] }; }),
  hints: d => ['Die Sternkarte neben dem Tisch nennt den Platz jedes Leitsterns. Die Spalten tragen Buchstaben, die Zeilen Zahlen.', d < 2 ? 'Schiebe die Platten nacheinander, bis der benannte Stern auf seinem Feld steht. Der zweite Stern der Platte wandert mit.' : 'Das Maul des Wals ist in den Tisch graviert und bewegt sich nicht: B5. Zähle von dort aus zum Auge und dann weiter.' + (d === 4 ? ' Eine Platte liegt verkehrt herum: Die Stirn gehört rechts vom Auge.' : ''), 'Leitsterne: ' + PLATTEN.slice(0, O1N[d]).map(p => `${p.n} auf ${feld(...STERNE[p.s[0]])}`).join(', ') + '.' + (d === 4 ? ' Platte 1 muss gewendet werden.' : '')],
  solve: (d, s) => { const q = s.puzzles.o1?.d ?? { v: O1V.slice(0, O1N[d]), f: Array.from({ length: O1N[d] }, (_, i) => d === 4 && i === 0) }; return q.v.flatMap((v: number[], i: number) => [...(q.f[i] ? [act('o1', 'wende', i)] : []), ...rep(Math.abs(v[0]), act('o1', 'schieb', [i, -Math.sign(v[0]), 0])), ...rep(Math.abs(v[1]), act('o1', 'schieb', [i, 0, -Math.sign(v[1])]))]); },
  spec: { clues: 'Sternkarte neben dem Tisch; eingravierte Umrisse und Raster auf der Grundplatte.', solution: 'Auge C4, Fluke L2, Flosse F8, Rücken H2 (je Grad die ersten 2 bis 4). Meister: Platte 1 zusätzlich wenden.', why: 'Die Grundplatte ist fest, deshalb hat jede Platte genau eine richtige Lage.', alt: 'Auch ohne Karte lösbar: Die Sterne müssen auf den gravierten Punkten des Umrisses liegen (bis „Normal“ sichtbar).', errors: 'Es gibt keinen Fehlversuch, die Prüfung läuft von selbst.', access: 'Lage als Feldname in der Liste; Leitsterne sind beschriftet, nicht nur farbig.', coop: 'Jede Person führt eine Platte.', save: 'Lage aller Platten.' },
};
// ------------------------------------------------------------------ O2 Das Spiegelkabinett
export type Bild = number[]; /** 3 × 3 Felder: 0 leer, 1 Kreis, 2 Dreieck, 3 Quadrat */
export const FIG: Bild[] = [[1, 0, 0, 1, 2, 0, 0, 0, 3], [0, 2, 0, 0, 1, 1, 3, 0, 0], [3, 3, 0, 0, 1, 0, 0, 2, 0], [0, 0, 1, 2, 0, 1, 0, 3, 0], [2, 0, 3, 0, 0, 1, 1, 0, 0]];
export type Spiegel = 'wand' | 'wasser' | 'ecke' | 'beide'; export const SPNAME: Record<Spiegel, string> = { wand: 'Wandspiegel', wasser: 'Wasserspiegel', ecke: 'Winkelspiegel', beide: 'Wand und Wasser' };
export const O2R: Spiegel[][] = [['wand', 'wand', 'wand'], ['wand', 'wasser', 'wand'], ['wand', 'wasser', 'ecke', 'wand'], ['wand', 'wasser', 'ecke', 'beide'], ['wasser', 'ecke', 'wand', 'beide', 'ecke']]; export const O2C = [3, 4, 5, 6, 6];
const fx = (b: Bild) => b.map((_, i) => b[Math.floor(i / 3) * 3 + 2 - (i % 3)]), fy = (b: Bild) => b.map((_, i) => b[(2 - Math.floor(i / 3)) * 3 + (i % 3)]), r90 = (b: Bild) => b.map((_, i) => b[(2 - (i % 3)) * 3 + Math.floor(i / 3)]);
export const gespiegelt = (b: Bild, k: Spiegel): Bild => (k === 'wand' ? fx(b) : k === 'wasser' ? fy(b) : k === 'beide' ? fx(fy(b)) : [...b]);
/** Die Bilder in den Spiegeln einer Runde; genau eines ist echt. */
export function o2bilder(d: Diff, r: number): { b: Bild[]; ok: number } { const f = FIG[r % 5], k = O2R[d][r], w = gespiegelt(f, k); const alle = [[...f], fx(f), fy(f), fx(fy(f)), r90(f), fx(r90(f))].filter(x => x.join() !== w.join()); const n = O2C[d], ok = (r * 2 + 1 + d) % n, b = alle.slice(0, n - 1); b.splice(ok, 0, w); return { b, ok }; }
const o2: PuzzleDef = {
  id: 'o2', level: 4, name: 'Das Spiegelkabinett', place: 'Spiegelkabinett im linken Seitenraum', view: 'o2', coins: 20, needs: ['o1'],
  goal: 'Finde in jeder Runde den einen Spiegel, der die Wahrheit zeigt.', learn: 'Vorhersagen, wie ein Ding in verschiedenen Spiegeln erscheinen muss.',
  init: () => ({ r: 0 }),
  op(d, op, a, c, df) {
    if (op !== 'wahl' || !intIn(a, 0, O2C[df] - 1)) return; const { ok } = o2bilder(df, d.r), n = O2R[df].length; c.ev.push({ e: 'spiegel', n: a, x: a === ok });
    if (a !== ok) { c.sfx('deny'); if (df >= 3 && d.r) { d.r = 0; c.say('Dieser Spiegel lügt. Die Figur auf dem Sockel springt zurück zur ersten.'); } else c.say('Dieser Spiegel lügt. Sein Bild verschwimmt.'); return; }
    d.r++; c.sfx('glass'); if (d.r === n) { d.r = n - 1; return true; } c.say(`Dieser Spiegel sagt die Wahrheit. Auf dem Sockel erscheint die ${['', 'zweite', 'dritte', 'vierte', 'fünfte'][d.r]} Figur.`);
  },
  onSolve(c) { c.s.flags.zimmer = true; c.doc('spiegelnotiz'); c.say('Alle Spiegel werden auf einmal klar. In einem von ihnen ist eine Tür zu sehen, und als du dich umdrehst, ist sie wirklich da.'); c.sfx('unlock'); },
  controls: (d, df) => { const { b } = o2bilder(df, d.r), z = (x: Bild) => [0, 1, 2].map(y => x.slice(y * 3, y * 3 + 3).map(v => ['–', 'Kreis', 'Dreieck', 'Quadrat'][v]).join(' ')).join(' / '); return [{ id: 'f', label: `Figur auf dem Sockel, Runde ${d.r + 1} von ${O2R[df].length}: ${SPNAME[O2R[df][d.r]]}`, value: z(FIG[d.r % 5]), buttons: [] }, ...b.map((x, i) => ({ id: 'm' + i, label: `Spiegel ${i + 1}`, value: z(x), buttons: [{ label: 'Dieser ist echt', op: 'wahl', a: i }] }))]; },
  hints: d => ['Am Sockel steht, um welche Art von Spiegel es geht. Das Blatt „Spiegelregeln“ sagt, was sie vertauscht.', 'Ein Wandspiegel vertauscht links und rechts, eine Wasserfläche oben und unten.' + (d >= 2 ? ' Ein Winkelspiegel spiegelt zweimal und zeigt dich so, wie andere dich sehen: unverändert.' : ''), 'Die echten Spiegel der Reihe nach: ' + O2R[d].map((_, r) => o2bilder(d, r).ok + 1).join(', ') + '.'],
  solve: (d, s) => O2R[d].slice(s.puzzles.o2?.d.r ?? 0).map((_, i) => act('o2', 'wahl', o2bilder(d, (s.puzzles.o2?.d.r ?? 0) + i).ok)),
  spec: { clues: 'Figur auf dem Sockel, Schild mit der Spiegelart, Blatt „Spiegelregeln“.', solution: 'Echte Spiegel je Runde: siehe Tipp 3 des jeweiligen Grades.', why: 'Jede Spiegelart vertauscht genau festgelegte Seiten; die Figuren sind unsymmetrisch, deshalb passt immer nur ein Bild.', alt: 'Ausschließen: Bilder, die nur gedreht sind, können kein Spiegelbild sein.', errors: 'Bis „Normal“ bleibt die Runde stehen, ab „Experte“ beginnt man von vorn.', access: 'Formen statt Farben; alle Bilder als Text in der Liste.', coop: 'Eine Person beschreibt die Figur, die andere steht vor den Spiegeln.', save: 'Erreichte Runde.' },
};
// ------------------------------------------------------------------ O3 Die unmögliche Treppe
export const O3Z = { a: 5, b: 9, h: 2 }; export const O3S = { a: 0, b: 0, h: 0 };
const o3ok = (d: any, df: Diff) => d.a === O3Z.a && (df < 1 || d.h === O3Z.h) && (df < 3 || d.b === O3Z.b);
/** Wie viele der sechs Stufen von hier aus aneinanderschließen. */
export const o3stufen = (d: any, df: Diff) => (o3ok(d, df) ? 6 : Math.max(0, 5 - Math.abs(ringStep(d.a, O3Z.a, 12)) - (df < 1 ? 0 : Math.abs(d.h - O3Z.h)) - (df < 3 ? 0 : Math.abs(ringStep(d.b, O3Z.b, 12)))));
const o3: PuzzleDef = {
  id: 'o3', level: 4, name: 'Die unmögliche Treppe', place: 'Schauglas vor der schwebenden Treppe', view: 'o3', coins: 30, needs: ['o1'], needItems: ['okular'],
  goal: 'Finde den Blickwinkel, aus dem die Bruchstücke eine Treppe ergeben.', learn: 'Dass Zusammenhang vom Standpunkt abhängen kann.',
  init: d => ({ ...O3S, h: d < 1 ? O3Z.h : 0, b: d < 3 ? O3Z.b : 0, ein: false }),
  op(d, op, a, c, df) {
    if (op === 'okular') { if (d.ein) return; if (!c.has('okular')) { c.say(c.has('okularglas') || c.has('fassung') ? 'Glas und Fassung gehören erst zusammen, dann ins Schauglas.' : 'Dem Schauglas fehlt das Okular. Ohne Linse sieht man nur Unschärfe.'); c.sfx('deny'); return; } c.drop('okular'); d.ein = true; c.sfx('click'); c.say('Das Okular sitzt. Durch das Glas schweben Steinstufen, die nicht zueinanderpassen.'); return; }
    if (!d.ein) { c.say('Ohne Okular ist im Schauglas nichts zu erkennen.'); c.sfx('deny'); return; }
    if (op === 'a' && (a === 1 || a === -1)) { d.a = mod(d.a + a, 12); if (df === 4) d.b = mod(d.b + a, 12); c.sfx('stone'); }
    if (op === 'b' && (a === 1 || a === -1)) { if (df < 3) { c.say('Der innere Ring ist verriegelt.'); return; } d.b = mod(d.b + a, 12); c.sfx('stone'); }
    if (op === 'h' && (a === 1 || a === -1)) { if (df < 1) { c.say('Die Höhe stimmt schon.'); return; } d.h = Math.min(4, Math.max(0, d.h + a)); c.sfx('dial'); }
    return o3ok(d, df);
  },
  onSolve(c) { c.s.flags.treppe = true; c.say('Die Bruchstücke rücken aneinander, und diesmal bleiben sie es auch. Aus einem Bild ist eine Treppe geworden. Sie trägt.'); c.sfx('gate'); },
  onReset(d, c) { if (d.ein) { const k = c.s.archive.indexOf('okular'); if (k >= 0) c.s.archive.splice(k, 1); if (!c.s.inv.includes('okular')) c.s.inv.push('okular'); } },
  controls: (d, df) => (!d.ein ? [{ id: 'o', label: 'Schauglas', value: 'ohne Okular', buttons: [{ label: 'Okular einsetzen', op: 'okular' }] }] : [{ id: 'a', label: 'Äußerer Ring', value: `Kerbe auf ${d.a || 12}${df <= 2 ? `, ${o3stufen(d, df)} von 6 Stufen schließen an` : ''}`, buttons: [{ label: 'Zurück', op: 'a', a: -1 }, { label: 'Weiter', op: 'a', a: 1 }] }, ...(df >= 3 ? [{ id: 'b', label: 'Innerer Ring', value: `Kerbe auf ${d.b || 12}`, buttons: [{ label: 'Zurück', op: 'b', a: -1 }, { label: 'Weiter', op: 'b', a: 1 }] }] : []), ...(df >= 1 ? [{ id: 'h', label: 'Blickhöhe', value: `Marke ${d.h + 1} von 5`, buttons: [{ label: 'Tiefer', op: 'h', a: -1 }, { label: 'Höher', op: 'h', a: 1 }] }] : [])]),
  hints: d => ['Das Okular besteht aus zwei Teilen: Das Glas liegt am Beobachterstuhl des Teleskops, die Fassung im Spiegelkabinett. Sieh dann durch das Schauglas und drehe die Plattform.', d >= 3 ? 'Der Treppenplan nennt Summe und Abstand der beiden Kerben. Die Blickhöhe ist die mittlere.' + (d === 4 ? ' Der äußere Ring nimmt den inneren mit, stelle ihn deshalb zuerst.' : '') : 'Achte auf die Kanten der Stufen: Je mehr davon aneinanderstoßen, desto näher bist du. Der Treppenplan nennt die Kerbe.', `Äußerer Ring auf 5${d >= 3 ? ', innerer Ring auf 9' : ''}${d >= 1 ? ', Blickhöhe auf Marke 3' : ''}.`],
  solve: (d, s) => { const q = s.puzzles.o3?.d ?? o3.init(d, s); const r: any[] = q.ein ? [] : [{ t: 'take', id: 'okularglas' }, { t: 'take', id: 'fassung' }, { t: 'combine', x: 'okularglas', y: 'fassung' }, act('o3', 'okular')]; const ka = ringStep(q.a, O3Z.a, 12), kb = ringStep(mod(q.b + (d === 4 ? ka : 0), 12), O3Z.b, 12), kh = O3Z.h - q.h; const seq = [...rep(Math.abs(kh), act('o3', 'h', Math.sign(kh))), ...(d >= 3 ? [] : []), ...rep(Math.abs(ka), act('o3', 'a', Math.sign(ka))), ...(d >= 3 ? rep(Math.abs(kb), act('o3', 'b', Math.sign(kb))) : [])]; return [...r, ...seq]; },
  spec: { clues: 'Treppenplan am Schauglas; das Bild im Schauglas selbst.', solution: 'Äußerer Ring 5; ab Anfänger Blickhöhe Marke 3; ab Experte innerer Ring 9.', why: 'Die Bruchstücke liegen verschieden weit entfernt auf denselben Sehstrahlen. Nur aus einem Punkt fügen sie sich.', alt: 'Allein durch Schauen lösbar: Die Kanten schließen sichtbar aneinander.', errors: 'Es gibt keinen Fehlversuch.', access: 'Zahl der anschließenden Stufen als Text (bis „Normal“), Kerben als Zahlen.', coop: 'Eine Person schaut, die andere dreht. Allein genauso lösbar.', save: 'Ringe, Höhe, eingesetztes Okular.' },
};
// ------------------------------------------------------------------ O4 Der künstliche Mond
/** Tag i = 0…29 steht für den 25. November bis 24. Dezember 1927; Mondalter = i + 1, am 24. Dezember ist Neumond. */
export const MKARTEN = [{ n: 'Der Abschied', i: 26 }, { n: 'Die erste Probe', i: 7 }, { n: 'Das Lichterfest', i: 14 }, { n: 'Die lange Nacht', i: 19 }]; export const O4N = [1, 2, 3, 3, 4];
export const tagName = (i: number) => (i < 6 ? `${25 + i}. November` : `${i - 5}. Dezember`);
/** Beleuchtete Streifen (0 bis 15) und Seite: 1 rechts (zunehmend), −1 links (abnehmend). */
export const phase = (i: number) => { const a = i + 1; return { n: a <= 15 ? a : 30 - a, s: a <= 15 ? 1 : -1 }; };
const o4: PuzzleDef = {
  id: 'o4', level: 4, name: 'Der künstliche Mond', place: 'Mondlampe im rechten Seitengang', view: 'o4', coins: 20, needs: [],
  goal: 'Stelle für jede Karte den Tag ein, an dem der Mond so aussah.', learn: 'Aus dem Bild des Mondes auf ein Datum schließen.',
  init: d => ({ t: Array(O4N[d]).fill(0), k: 0 }),
  op(d, op, a, c, df) {
    if (op === 'karte' && intIn(a, 0, d.t.length - 1)) { d.k = a; c.sfx('page'); }
    if (op === 'tag' && intIn(a, -7, 7) && a) { d.t[d.k] = mod(d.t[d.k] + a, 30); c.sfx('dial'); }
    if (op === 'pruef') { const k = d.t.filter((v: number, i: number) => v === MKARTEN[i].i).length; c.ev.push({ e: 'mond', x: k }); if (k === d.t.length) return true; c.sfx('deny'); c.say(df <= 2 && d.t.length > 1 ? `Die Lampe flackert. ${k} von ${d.t.length} Tagen stimmen.` : 'Die Lampe flackert. So sah der Mond an diesem Tag nicht aus.'); }
  },
  onSolve(c) { c.doc('mondkarte'); c.say('Der Mond aus Milchglas geht über dir auf. Unter der Lampe kommt eine Karte hervor.'); },
  controls: (d, df) => [...d.t.map((v: number, i: number) => { const p = phase(MKARTEN[i].i), q = phase(v); return { id: 'k' + i, label: `Karte „${MKARTEN[i].n}“: ${p.n} Streifen hell${p.n === 15 ? '' : `, ${(df >= 3 ? -p.s : p.s) > 0 ? 'rechts' : 'links'}${df >= 3 ? ' (im Spiegelteleskop)' : ''}`}`, value: `${tagName(v)}: ${q.n} Streifen hell${q.n === 15 || !q.n ? '' : q.s > 0 ? ', rechts' : ', links'}${d.k === i ? ' (gewählt)' : ''}`, buttons: [{ label: 'Karte wählen', op: 'karte', a: i }] }; }), { id: 't', label: 'Tagesring der gewählten Karte', buttons: [{ label: '−7', op: 'tag', a: -7 }, { label: '−1', op: 'tag', a: -1 }, { label: '+1', op: 'tag', a: 1 }, { label: '+7', op: 'tag', a: 7 }] }, { id: 'go', label: 'Lampe', buttons: [{ label: 'Einschalten', op: 'pruef' }] }],
  hints: d => ['Der Mondkalender hängt neben der Lampe. Jeden Tag kommt ein heller Streifen dazu oder einer geht weg.', 'Ist die rechte Seite hell, nimmt der Mond zu. Ist die linke hell, nimmt er ab. Am 9. Dezember ist er voll.' + (d >= 3 ? ' Das Spiegelteleskop hat die Karten seitenverkehrt gezeichnet, dreh sie in Gedanken um.' : ''), MKARTEN.slice(0, O4N[d]).map(k => `${k.n}: ${tagName(k.i)}`).join(', ') + '.'],
  solve: (d, s) => { const t = s.puzzles.o4?.d.t ?? Array(O4N[d]).fill(0); return [...MKARTEN.slice(0, O4N[d]).flatMap((k, i) => { let v = ringStep(t[i], k.i, 30); const r = [act('o4', 'karte', i)]; while (v) { const q = Math.abs(v) >= 7 ? 7 * Math.sign(v) : Math.sign(v); r.push(act('o4', 'tag', q)); v -= q; } return r; }), act('o4', 'pruef')]; },
  spec: { clues: 'Karten mit gezeichneten Mondphasen, Mondkalender neben der Lampe, der Mond selbst.', solution: 'Abschied 21. Dezember, erste Probe 2. Dezember, Lichterfest 9. Dezember, lange Nacht 14. Dezember (je Grad die ersten 1 bis 4).', why: 'Zahl der hellen Streifen und helle Seite kommen im Monat genau einmal vor.', alt: 'Durch Drehen und Vergleichen von Karte und Mond lösbar.', errors: 'Ein falscher Tag hat keine Folge.', access: 'Streifen als Zahl, Seite als Wort.', coop: 'Jede Person übernimmt eine Karte.', save: 'Eingestellte Tage.' },
};
// ------------------------------------------------------------------ O5 Das umgekehrte Zimmer
export const DINGE: { n: string; z: string; s: string; f: string }[] = [
  { n: 'Wanduhr', z: 'Zeiger auf 4 Uhr', s: 'Zeiger auf 8 Uhr', f: 'Zeiger auf 4 Uhr' }, { n: 'Globus', z: 'steht links auf dem Regal', s: 'steht rechts auf dem Regal', f: 'steht links auf dem Regal' },
  { n: 'Bücher', z: 'fünf stehen', s: 'fünf stehen', f: 'vier stehen, eines liegt' }, { n: 'Sessel', z: 'zeigt zum Glas', s: 'zeigt zum Glas', f: 'zeigt vom Glas weg' }, { n: 'Tischlampe', z: 'brennt', s: 'brennt', f: 'ist aus' },
  { n: 'Schild über der Tür', z: 'STERNE, lesbar', s: 'STERNE, in Spiegelschrift', f: 'STERNE, lesbar' }, { n: 'Vase', z: 'drei Blumen', s: 'drei Blumen', f: 'zwei Blumen' }, { n: 'Fernrohr', z: 'zeigt zum Glas', s: 'zeigt zum Glas', f: 'zeigt vom Glas weg' }];
export const O5F = [[4, 6], [2, 4, 6], [2, 3, 6, 7], [0, 3, 5, 7], [0, 2, 3, 5, 6]];
const o5: PuzzleDef = {
  id: 'o5', level: 4, name: 'Das umgekehrte Zimmer', place: 'Theas Arbeitszimmer hinter dem Spiegelkabinett', view: 'o5', coins: 20, needs: ['o2'],
  goal: 'Markiere alles, was im Spiegelzimmer nicht stimmt.', learn: 'Zwischen richtiger Spiegelung und echtem Unterschied unterscheiden.',
  init: () => ({ m: [] as number[] }),
  op(d, op, a, c, df) {
    if (op === 'mark' && intIn(a, 0, 7)) { const k = d.m.indexOf(a); if (k < 0) d.m.push(a); else d.m.splice(k, 1); c.sfx('click'); }
    if (op === 'pruef') { const w = O5F[df], r = d.m.filter((x: number) => w.includes(x)).length, z = d.m.length - r; if (r === w.length && !z) return true; c.sfx('deny'); c.say(df <= 1 ? `${r} von ${w.length} Fehlern gefunden${z ? `, ${z} zu viel markiert` : ''}.` : df === 2 ? `${r} richtig markiert${z ? `, ${z} zu viel` : ''}. Das Glas bleibt trüb.` : 'Das Glas bleibt trüb. Etwas fehlt noch, oder etwas ist zu viel.'); }
  },
  onSolve(c) { c.doc('thea_tagebuch'); c.say('Das Glas gibt nach wie Wasser. Für einen Augenblick stehst du auf beiden Seiten.'); c.sfx('chime'); },
  controls: (d, df) => [...DINGE.map((q, i) => ({ id: 'd' + i, label: q.n, value: `Zimmer: ${q.z}. Spiegel: ${O5F[df].includes(i) ? q.f : q.s}.${d.m.includes(i) ? ' Markiert.' : ''}`, buttons: [{ label: d.m.includes(i) ? 'Markierung löschen' : 'Stimmt nicht', op: 'mark', a: i }] })), { id: 'go', label: 'Glasrahmen', value: df <= 1 ? `${O5F[df].length} Fehler sind versteckt` : undefined, buttons: [{ label: 'Prüfen', op: 'pruef' }] }],
  hints: d => ['Vergleiche das Zimmer vor dem Glas mit dem dahinter. Vieles muss seitenverkehrt sein, das ist noch kein Fehler.', d >= 3 ? 'Verdächtig ist alles, was sich nicht umgedreht hat: Schrift, die man lesen kann, eine Uhr mit gleicher Zeit, ein Sessel, der nicht zum Glas zurückschaut.' : 'Zähle Bücher und Blumen, und sieh nach, welche Lampen brennen.' + (d === 2 ? ' Achte auch darauf, wohin Sessel und Fernrohr zeigen: Was zum Glas zeigt, muss auch im Spiegel zum Glas zeigen.' : ''), 'Falsch sind: ' + O5F[d].map(i => DINGE[i].n).join(', ') + '.'],
  solve: (d, s) => { const m: number[] = s.puzzles.o5?.d.m ?? [], w = O5F[d]; return [...m.filter(x => !w.includes(x)), ...w.filter(x => !m.includes(x))].map(i => act('o5', 'mark', i)).concat(act('o5', 'pruef')); },
  spec: { clues: 'Das Zimmer selbst und sein Gegenstück hinter dem Glas; Zettel am Rahmen.', solution: 'Entdecker Lampe, Vase; Anfänger dazu Bücher; Normal Bücher, Sessel, Vase, Fernrohr; Experte Uhr, Sessel, Schild, Fernrohr; Meister Uhr, Bücher, Sessel, Schild, Vase.', why: 'Ein echter Spiegel vertauscht links und rechts. Was unverändert blieb oder in der Anzahl abweicht, ist falsch.', alt: 'Reihenfolge der Markierungen beliebig.', errors: 'Bis „Normal“ nennt das Glas die Zahl der Treffer.', access: 'Beide Seiten sind in der Liste beschrieben; keine Farbunterschiede.', coop: 'Eine Person im Zimmer, eine am Glas.', save: 'Alle Markierungen.' },
};
// ------------------------------------------------------------------ O6 Die Planetenmaschine
export const O6P = [[2, 3], [3, 4], [3, 4, 5], [4, 5, 7], [3, 4, 5, 7]], O6K = [5, 7, 37, 93, 199]; export const PLANET = ['Merkur', 'Venus', 'Mars', 'Jupiter'];
/** Stellung eines Planeten: 0 steht an der goldenen Kerbe. */
export const o6pos = (d: Diff, i: number, n: number) => mod(n - O6K[d], O6P[d][i]); const ggt = (a: number, b: number): number => (b ? ggt(b, a % b) : a);
export const o6schritt = (d: Diff, h: boolean[]) => O6P[d].reduce((a, p, i) => (h[i] ? (a * p) / ggt(a, p) : a), 1);
const o6: PuzzleDef = {
  id: 'o6', level: 4, name: 'Die Planetenmaschine', place: 'Galerie über der Treppe', view: 'o6', coins: 30, needs: ['o3'],
  goal: 'Bringe alle Planeten zugleich an die goldene Kerbe.', learn: 'Umlaufzeiten verbinden: Wann treffen sich verschieden schnelle Dinge?',
  init: d => ({ n: 0, h: O6P[d].map(() => false) }),
  op(d, op, a, c, df) {
    if (op === 'halt' && intIn(a, 0, d.h.length - 1)) { d.h[a] = !d.h[a]; c.sfx('click'); }
    if (op === 'dreh' && (a === 1 || a === -1)) { const g = O6P[df].reduce((x, y) => x * y, 1); d.n = mod(d.n + a * o6schritt(df, d.h), g); c.sfx('clockwork'); c.ev.push({ e: 'planeten', n: a * o6schritt(df, d.h) }); if (O6P[df].every((_, i) => !o6pos(df, i, d.n))) return true; if (d.h.every(Boolean)) c.say('Alle Planeten sind gekoppelt. So kommt die Maschine immer wieder genau dort an, wo sie war.'); }
  },
  onSolve(c) { c.doc('planetenkarte'); c.say('Alle Planeten stehen in einer Linie, und der Schatten des letzten fällt genau auf den Kartentisch.'); c.sfx('clockwork'); },
  controls: (d, df) => [...O6P[df].map((p, i) => ({ id: 'p' + i, label: `${PLANET[i]}, Umlauf in ${p} Schritten`, value: `${o6pos(df, i, d.n) ? `${mod(-o6pos(df, i, d.n), p)} Schritte vor der Kerbe` : 'steht an der Kerbe'}${d.h[i] ? ', gekoppelt' : ''}`, buttons: [{ label: d.h[i] ? 'Lösen' : 'Koppeln', op: 'halt', a: i }] })), { id: 'k', label: 'Kurbel', value: `Eine Drehung = ${o6schritt(df, d.h)} Schritte`, buttons: [{ label: 'Zurück', op: 'dreh', a: -1 }, { label: 'Weiter', op: 'dreh', a: 1 }] }],
  hints: d => ['Jeder Planet braucht verschieden viele Schritte für einen Umlauf. Koppelst du einen an die Kurbel, dreht sie immer um seinen ganzen Umlauf weiter.', 'Bringe erst einen Planeten an die Kerbe und kopple ihn. Von da an bleibt er dort, während du die anderen weiterdrehst. Dann den nächsten.', `${O6P[d].map((_, i) => PLANET[i]).join(', ')} nacheinander: drehen, bis der Planet an der Kerbe steht, koppeln, weiter. Insgesamt sind es ${O6K[d]} Schritte vorwärts.`],
  solve: (d, s) => { const q = s.puzzles.o6?.d ?? { n: 0, h: O6P[d].map(() => false) }; const r: any[] = []; let n = q.n; q.h.forEach((x: boolean, i: number) => x && r.push(act('o6', 'halt', i))); const h = O6P[d].map(() => false), g = O6P[d].reduce((x, y) => x * y, 1); for (let i = 0; i < h.length; i++) { while (o6pos(d, i, n)) { n = mod(n + o6schritt(d, h), g); r.push(act('o6', 'dreh', 1)); if (O6P[d].every((_, k) => !o6pos(d, k, n))) return r; } h[i] = true; r.push(act('o6', 'halt', i)); } return r; },
  spec: { clues: 'Planetenheft auf der Galerie; Teilstriche an jeder Bahn; die Kupplungen an der Kurbel.', solution: 'Planeten der Reihe nach an die Kerbe drehen und koppeln. Insgesamt 5, 7, 37, 93 oder 199 Schritte.', why: 'Gekoppelte Planeten drehen immer volle Umläufe und bleiben deshalb stehen. Es gibt genau eine Stellung je gemeinsamem Umlauf.', alt: 'Auch durch einzelnes Weiterdrehen oder Rückwärtsdrehen erreichbar.', errors: 'Kein Fehlversuch möglich.', access: 'Abstand zur Kerbe steht als Zahl in der Liste.', coop: 'Zu zweit: eine Person kurbelt, die andere koppelt.', save: 'Stellung und Kupplungen.' },
};
// ------------------------------------------------------------------ O7 Die Karte ohne Norden
/** Orte auf der Karte, y nach oben; gesucht ist Punkt C, von dem aus das Zentrum genau „oben“ liegt. */
export const ORTE: { n: string; x: number; y: number }[] = [{ n: 'Zentrum', x: 0, y: 1 }, { n: 'Gärten', x: -4, y: .5 }, { n: 'Konzerthaus', x: 3.6, y: 2 }, { n: 'Bahnhof', x: 0, y: -5 }, { n: 'Werft', x: 2.2, y: -4 }];
export const PUNKTE: [number, number][] = [[-2.6, 3.6], [3.2, -.6], [0, -2.4], [-2.4, -2.6], [2, 4.4], [.1, 3.8], [-4.6, -4], [4.6, -2.8]]; export const O7N = [4, 5, 6, 8, 8]; export const O7Z = { r: 7, n: 2 };
const win = (p: [number, number], q: { x: number; y: number }) => Math.atan2(q.x - p[0], q.y - p[1]), dw = (a: number, b: number) => { const k = mod(a - b, 2 * Math.PI); return k > Math.PI ? k - 2 * Math.PI : k; }, weit = (p: [number, number], q: { x: number; y: number }) => Math.hypot(q.x - p[0], q.y - p[1]);
type Sicht = { t: string; ok: (p: [number, number]) => boolean }; const rechtsVon = (a: number, b: number) => (p: [number, number]) => dw(win(p, ORTE[a]), win(p, ORTE[b])) > .15, linksVon = (a: number, b: number) => (p: [number, number]) => dw(win(p, ORTE[a]), win(p, ORTE[b])) < -.15, hinter = (a: number, b: number) => (p: [number, number]) => Math.abs(dw(win(p, ORTE[a]), win(p, ORTE[b]) + Math.PI)) < .12;
export const O7R: Sicht[][] = [
  [{ t: 'Blicke ich zum Zentrum, liegt der Bahnhof genau in meinem Rücken.', ok: hinter(3, 0) }, { t: 'Die Gärten sehe ich links vom Zentrum.', ok: linksVon(1, 0) }],
  [{ t: 'Blicke ich zum Zentrum, liegt der Bahnhof genau in meinem Rücken.', ok: hinter(3, 0) }, { t: 'Die Gärten sehe ich links vom Zentrum, das Konzerthaus rechts davon.', ok: p => linksVon(1, 0)(p) && rechtsVon(2, 0)(p) }],
  [{ t: 'Blicke ich zum Zentrum, sehe ich die Gärten links und das Konzerthaus rechts davon.', ok: p => linksVon(1, 0)(p) && rechtsVon(2, 0)(p) }, { t: 'Der Bahnhof liegt genau in meinem Rücken.', ok: hinter(3, 0) }],
  [{ t: 'Blicke ich zum Zentrum, sehe ich die Gärten links und das Konzerthaus rechts davon.', ok: p => linksVon(1, 0)(p) && rechtsVon(2, 0)(p) }, { t: 'Der Bahnhof liegt hinter mir, und er ist mir näher als das Zentrum.', ok: p => Math.abs(dw(win(p, ORTE[3]), win(p, ORTE[0]) + Math.PI)) < .6 && weit(p, ORTE[3]) < weit(p, ORTE[0]) }],
  [{ t: 'Blicke ich zum Zentrum, sehe ich die Gärten links und das Konzerthaus rechts davon.', ok: p => linksVon(1, 0)(p) && rechtsVon(2, 0)(p) }, { t: 'Drehe ich mich zum Bahnhof um, steht die Werft links von ihm.', ok: linksVon(4, 3) }, { t: 'Der Bahnhof liegt hinter mir, und er ist mir näher als das Zentrum.', ok: p => Math.abs(dw(win(p, ORTE[3]), win(p, ORTE[0]) + Math.PI)) < .6 && weit(p, ORTE[3]) < weit(p, ORTE[0]) }],
];
const o7: PuzzleDef = {
  id: 'o7', level: 4, name: 'Die Karte ohne Norden', place: 'Runder Kartentisch am Galeriefenster', view: 'o7', coins: 30, needs: ['o3'],
  goal: 'Finde auf der Karte den Punkt, an dem du stehst, und drehe sie in die richtige Lage.', learn: 'Sich ohne Himmelsrichtung nur nach Landmarken orientieren.',
  init: d => ({ r: 0, w: d >= 3, n: -1 }),
  op(d, op, a, c, df) {
    if (op === 'dreh' && (a === 1 || a === -1)) { d.r = mod(d.r + a, 12); c.sfx('page'); } if (op === 'wende') { if (df < 3) { c.say('Auf der Rückseite ist nichts zu sehen.'); return; } d.w = !d.w; c.sfx('page'); } if (op === 'nadel' && intIn(a, 0, O7N[df] - 1)) { d.n = a; c.sfx('click'); }
    if (op === 'pruef') { const r = d.r === O7Z.r, n = d.n === O7Z.n, w = !d.w; if (r && n && w) return true; c.sfx('deny'); if (d.n < 0) c.say('Die Nadel steckt noch nirgends.'); else c.say(df >= 3 ? 'Die Karte und der Blick aus dem Fenster passen nicht zusammen.' : n ? 'Der Punkt stimmt, doch der Pfeil im Tisch zeigt noch nicht zum Zentrum.' : 'Von diesem Punkt aus sähe die Stadt anders aus.'); }
  },
  onSolve(c) { c.doc('horizontplan'); c.say('Das Fenster und die Karte zeigen dasselbe. Unter dem Kartenrand klemmt ein gefalteter Plan des Hauses.'); c.sfx('page'); },
  controls: (d, df) => [{ id: 'k', label: 'Karte', value: `${d.w ? 'Rückseite oben, Schrift seitenverkehrt. ' : ''}Der Pfeil im Tisch zeigt ${o7richtung(d)}.`, buttons: [{ label: 'Links drehen', op: 'dreh', a: -1 }, { label: 'Rechts drehen', op: 'dreh', a: 1 }, ...(df >= 3 ? [{ label: 'Wenden', op: 'wende' }] : [])] }, { id: 'n', label: 'Nadel', value: d.n < 0 ? 'steckt nirgends' : 'steckt in Punkt ' + 'ABCDEFGH'[d.n], buttons: Array.from({ length: O7N[df] }, (_, i) => ({ label: 'ABCDEFGH'[i], op: 'nadel', a: i })) }, ...PUNKTE.slice(0, O7N[df]).map((p, i) => ({ id: 'l' + i, label: 'Von Punkt ' + 'ABCDEFGH'[i], value: 'im Uhrzeigersinn: ' + [...ORTE].sort((x, y) => mod(win(p, x) - win(p, ORTE[0]) + .0001, 6.2832) - mod(win(p, y) - win(p, ORTE[0]) + .0001, 6.2832)).map(o => `${o.n} (${weit(p, o).toFixed(1).replace('.', ',')})`).join(', '), buttons: [] })), { id: 'go', label: 'Tisch', buttons: [{ label: 'Karte festlegen', op: 'pruef' }] }],
  hints: d => ['Neben dem Tisch liegt Theas Beschreibung ihres Fensterblicks. Suche zuerst den Punkt, dann drehe die Karte.' + (d >= 3 ? ' Lies auch, wie herum die Schrift steht.' : ''), 'Denke dich nacheinander in jeden Punkt hinein und blicke zum Zentrum. Was liegt links, was rechts? Der Pfeil im Tisch zeigt immer in Blickrichtung.' + (d >= 3 ? ' Liegt die Karte verkehrt herum, sind links und rechts vertauscht.' : ''), `Punkt C, die Karte so drehen, dass das Zentrum von dort aus genau in Pfeilrichtung liegt${d >= 3 ? ', vorher wenden' : ''}.`],
  solve: (d, s) => { const q = s.puzzles.o7?.d ?? { r: 0, w: d >= 3, n: -1 }; const k = ringStep(q.r, O7Z.r, 12); return [...(q.w ? [act('o7', 'wende')] : []), ...rep(Math.abs(k), act('o7', 'dreh', Math.sign(k))), act('o7', 'nadel', O7Z.n), act('o7', 'pruef')]; },
  spec: { clues: 'Theas Fensterblick auf dem Tischrand; Pfeil im Tisch; Karte mit Landmarken.', solution: 'Nadel in Punkt C, Karte so drehen, dass das Zentrum von C aus in Pfeilrichtung liegt; ab Experte vorher wenden.', why: 'Nur von einem Punkt aus stimmen alle Aussagen über links, rechts, Rücken und Entfernung; der Test prüft alle Punkte.', alt: 'Reihenfolge von Drehen, Wenden und Nadel beliebig.', errors: 'Bis „Normal“ sagt das Spiel, ob Punkt oder Lage falsch ist.', access: 'Zu jedem Punkt nennt die Liste Reihenfolge und Entfernung der Landmarken.', coop: 'Eine Person liest den Fensterblick vor, die andere dreht die Karte.', save: 'Lage, Seite und Nadel.' },
};
/** Wohin der Pfeil von Punkt C aus zeigt, in Worten. */
function o7richtung(d: any) { const k = mod((d.w ? -1 : 1) * (O7Z.r - d.r), 12); return k === 0 ? (d.w ? 'auf der gespiegelten Seite nach oben' : 'vom Bahnhof genau zum Zentrum') : `${k * 30} Grad an der Linie vom Bahnhof zum Zentrum vorbei`; }
// ------------------------------------------------------------------ O8 Der Horizont aus Glas
export const TORE = ['Wal', 'Mond', 'Stern', 'Treppe', 'Spiegel', 'Planet', 'Welle', 'Krone']; export const O8N = [2, 3, 3, 4, 4]; export const O8ZIEL = [1, 5, 4, 1, 5];
/** Je Ring zwei Wege [innen, außen] in Achteln, bei Drehung 0. */
export const WEGE: [number, number][][] = [[[0, 1], [3, 6]], [[2, 2], [5, 3]], [[2, 5], [6, 4]], [[0, 7], [4, 2]]]; export const O8S = [2, 6, 1, 4];
/** Verfolgt den Weg von der Mitte (Achtel 0) nach außen. Ergebnis: Achtel je Ring, −1 ab der Lücke. */
export function o8weg(r: number[]): number[] { let c = 0; const w = [0]; for (let i = 0; i < r.length; i++) { const k = c < 0 ? undefined : WEGE[i].find(q => mod(q[0] + r[i], 8) === c); c = k ? mod(k[1] + r[i], 8) : -1; w.push(c); } return w; }
export const o8dreh = (d: Diff, r: number[], i: number, a: number) => r.map((v, k) => mod(v + (k === i ? a : d >= 2 && k === i + 1 ? (d === 4 ? -a : a) : 0), 8));
export function o8loesung(d: Diff, r0: number[]): [number, number][] { const ziel = O8ZIEL[d], key = (r: number[]) => r.join(); const v = new Map<string, { p: string; m: [number, number] } | null>([[key(r0), null]]); let q = [r0]; while (q.length) { const nx: number[][] = []; for (const r of q) { if (o8weg(r).at(-1) === ziel) { const l: [number, number][] = []; let k = key(r); while (v.get(k)) { const e = v.get(k)!; l.unshift(e.m); k = e.p; } return l; } for (let i = 0; i < r.length; i++) for (const a of [1, -1]) { const n = o8dreh(d, r, i, a); if (!v.has(key(n))) { v.set(key(n), { p: key(r), m: [i, a] }); nx.push(n); } } } q = nx; } return []; }
const o8: PuzzleDef = {
  id: 'o8', level: 4, name: 'Der Horizont aus Glas', place: 'Drehwerk in der Mitte der Kuppelhalle', view: 'o8', coins: 50, needs: ['o1', 'o2', 'o3', 'o4', 'o5', 'o6', 'o7'],
  goal: 'Drehe die Ringe des Hauses, bis ein durchgehender Weg zum verborgenen Tor führt.', learn: 'Räume in Gedanken drehen und mehrere Hinweise zu einem Ziel verbinden.',
  init: d => ({ r: O8S.slice(0, O8N[d]) }),
  op(d, op, a, c, df) {
    if (op === 'ring' && Array.isArray(a) && intIn(a[0], 0, d.r.length - 1) && (a[1] === 1 || a[1] === -1)) { d.r = o8dreh(df, d.r, a[0], a[1]); c.sfx('stone'); c.ev.push({ e: 'haus', x: a }); }
    if (op === 'oeffne') { const w = o8weg(d.r), z = w.at(-1)!; if (z === O8ZIEL[df]) return true; c.sfx('deny'); if (z < 0) c.say(`Der Weg bricht am ${['ersten', 'zweiten', 'dritten', 'vierten'][w.indexOf(-1) - 1]} Ring ab.`); else c.say(df <= 2 ? `Der Weg führt zum Zeichen „${TORE[z]}“. Dahinter ist nur Glas.` : 'Der Weg ist durchgehend, aber an diesem Zeichen ist nur Glas.'); }
  },
  onSolve(c) { c.s.flags.horizont = true; c.ev.push({ e: 'transform' }); },
  controls: d => { const w = o8weg(d.r); return [...d.r.map((v: number, i: number) => ({ id: 'r' + i, label: `Ring ${i + 1}${i ? '' : ' (innen)'}`, value: `Wege: ${WEGE[i].map(q => `${TORE[mod(q[0] + v, 8)]} → ${TORE[mod(q[1] + v, 8)]}`).join('; ')}. ${w[i + 1] < 0 ? 'Kein Anschluss' : 'Weg läuft bis ' + TORE[w[i + 1]]}`, buttons: [{ label: 'Links', op: 'ring', a: [i, -1] }, { label: 'Rechts', op: 'ring', a: [i, 1] }] })), { id: 'go', label: 'Horizont', value: 'Der Weg beginnt in der Mitte beim Zeichen „Wal“.', buttons: [{ label: 'Haus in Bewegung setzen', op: 'oeffne' }] }]; },
  hints: d => ['Der Plan aus dem Kartentisch sagt, bei welchem Zeichen das verborgene Tor liegt. Der Weg beginnt in der Mitte.', 'Arbeite von innen nach außen: erst den inneren Ring an den Anfang anschließen, dann den nächsten an ihn.' + (d >= 2 ? ' Jeder Ring nimmt den nächstäußeren mit' + (d === 4 ? ', und zwar in die Gegenrichtung' : '') + '. Stelle deshalb zuerst innen, dann außen.' : ''), `Ziel ist das Zeichen „${TORE[O8ZIEL[d]]}“. Von der Ausgangslage: ${zuege(o8loesung(d, O8S.slice(0, O8N[d])))}.`],
  solve: (d, s) => [...o8loesung(d, s.puzzles.o8?.d.r ?? O8S.slice(0, O8N[d])).map(m => act('o8', 'ring', m)), act('o8', 'oeffne')],
  spec: { clues: 'Horizontplan (aus „Die Karte ohne Norden“), Mondkarte, Planetenkarte, Zeichen am Rand des Drehwerks.', solution: 'Durchgehender Weg vom Wal in der Mitte zum Zielzeichen: Entdecker Mond, Anfänger Planet, Normal Spiegel, Experte Mond, Meister Planet. Züge siehe Tipp 3.', why: 'Der Weg muss an jedem Ring anschließen; der Plan legt das Ende fest.', alt: 'Es gibt mehrere Stellungen der Ringe mit gültigem Weg, alle werden anerkannt.', errors: 'Das Spiel nennt den Ring, an dem der Weg abbricht.', access: 'Alle Wege stehen als Wörter in der Liste; Zeichen statt Farben.', coop: 'Jede Person dreht einen Ring.', save: 'Stellung aller Ringe.' },
};
const zuege = (l: [number, number][]) => { const r: string[] = []; for (let i = 0; i < l.length; ) { let j = i; while (j < l.length && l[j][0] === l[i][0] && l[j][1] === l[i][1]) j++; r.push(`Ring ${l[i][0] + 1} ${j - i}-mal nach ${l[i][1] > 0 ? 'rechts' : 'links'}`); i = j; } return r.join(', ') || 'nichts zu drehen'; };
register({
  n: 4, key: 'level4', name: 'Das Observatorium der unmöglichen Spiegel', sub: 'Level 4', intro: intro4, outro: outro4, fragment: 'raum', goal: 'Den Horizont aus Glas öffnen und den verborgenen Zugang zum Herzen finden.', voice: ARCHIV4, choice: CHOICE4, music: 'sterne', rooms: { zimmer: 'zimmer', o5: 'zimmer', kabinett: 'kabinett', o2: 'kabinett' },
  puzzles: [o1, o2, o3, o4, o5, o6, o7, o8], docs: docs4,
  items: [
    { id: 'okularglas', level: 4, name: 'Geschliffene Linse', text: 'Schwer, klar und kühl. Alles, was man hindurch ansieht, steht auf dem Kopf.', model: 'linsenglas', scale: 9 }, { id: 'fassung', level: 4, name: 'Messingfassung', text: 'Ein Ring mit Gewinde und drei winzigen Schrauben. Die Linse dazu fehlt.', model: 'fassung', scale: 9 },
    { id: 'okular', level: 4, name: 'Okular', text: 'Linse und Fassung, sauber verschraubt.', model: 'okular', scale: 9, detail: 'Am Rand eingraviert: „Erst den Standpunkt ändern, dann die Meinung. T. F.“' },
    { id: 'komet', level: 4, name: 'Kleiner Komet', text: 'Eine Anstecknadel aus Silber mit drei Schweifen. Einer davon ist krumm.', model: 'komet', scale: 9, detail: 'Hinten steht: „Für die Entdeckerin. Von Papa.“' },
  ],
  combos: [{ x: 'okularglas', y: 'fassung', out: 'okular', text: 'Drei Schrauben, eine Vierteldrehung. Das Okular ist vollständig.' }],
  secrets: [
    { id: 's4_kiste', level: 4, name: 'Die Kiste zum Draufstellen', where: 'Neben dem großen Teleskop: eine kleine Holzkiste mit Fußabdrücken.', text: 'Unter dem Deckel liegt eine Anstecknadel. Jemand war zu klein für das Okular und hat trotzdem etwas entdeckt.', give: ['komet'] },
    { id: 's4_blind', level: 4, name: 'Der blinde Spiegel', where: 'Im Spiegelkabinett: der schmale Spiegel, in dem man nichts sieht.', text: 'Der Spiegel ist nur angelehnt. Dahinter steckt ein Brief, der nie abgeschickt wurde.', doc: 'helene_geheim4' },
    { id: 's4_schublade', level: 4, name: 'Die Schublade, die es nur einmal gibt', where: 'In Theas Arbeitszimmer: eine Schublade am Schreibtisch, die im Spiegelzimmer fehlt.', text: 'Zwischen Bleistiften liegt ein gefaltetes Blatt mit einer langen Rechnung.', doc: 'thea_rechnung' },
  ],
  pickups: { okularglas: { item: 'okularglas' }, fassung: { item: 'fassung' } },
  doors: [{ id: 'zimmer', name: 'Theas Arbeitszimmer', open: s => !!s.flags.zimmer, why: 'Die Türflügel sehen aufgemalt aus und geben nicht nach. In den Spiegeln sieht es anders aus.' }],
  objective(s) {
    if (s.levelsDone.includes(4)) return 'Der Horizont steht offen. Darunter leuchtet das Herz der Stadt.'; if (done(s, 'o8')) return 'Geh über die Glasbrücke zum verborgenen Tor.';
    for (const [i, t] of [['o1', 'Füge am Kartentisch das Sternbild des Wals zusammen.'], ['o4', 'Stelle an der Mondlampe die richtigen Tage ein.'], ['o2', 'Finde im Spiegelkabinett die ehrlichen Spiegel.'], ['o3', 'Baue das Okular und finde den Blickwinkel zur Treppe.'], ['o5', 'Vergleiche Theas Arbeitszimmer mit seinem Spiegelbild.'], ['o6', 'Bringe auf der Galerie die Planeten in eine Linie.'], ['o7', 'Finde auf der Karte ohne Norden deinen Standort.'], ['o8', 'Drehe das Haus, bis der Weg zum Tor führt.']]) if (!done(s, i)) return t; return '';
  },
});
