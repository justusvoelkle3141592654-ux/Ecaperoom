/** Level 5: Das Herz von Abyssia. Regeln; Texte in content5.ts, Darstellung in src/levels/level5.ts. */
import { register, mod, type PuzzleDef, type Diff, type GameState, type Action } from './core';
import { act, rep, isDone, intIn, perms, ringStep, S } from './kit';
import { docs5, intro5, outro5, ARCHIV5 } from './content5';
const done = isDone;
export const VIERTEL = ['Empfang', 'Gärten', 'Konzerthaus', 'Observatorium', 'Wohnviertel'];

// ------------------------------------------------------------------ H1 Archiv der Stimmen
export const PERS = ['Clara Voss', 'Edgar Lund', 'Ilse Tamm', 'Thea Falk', 'Anton Brehm', 'Jonas Reuter', 'Helene Marwitz'];
export const ORTE = ['Gärten', 'Observatorium', 'Konzerthaus', 'Empfangshalle', 'Kernkammer', 'Tauchwerft'];
export const TAGE = ['2. Mai: Eröffnung', '15. November: vor der Abstimmung', '2. Dezember: erste Probe', '9. Dezember: Lichterfest', '20. Dezember: letzter Zug', '1. August: Sommerfest'];
/** Walze i: Verfasser, Ort, Tag */
export const H1L = [[0, 0, 0], [1, 1, 1], [2, 2, 3], [3, 3, 4], [4, 4, 2]];
export const H1N = [3, 3, 4, 5, 5]; export const H1S = [2, 3, 3, 3, 3]; export const H1W = (d: Diff, k: number) => (d < 3 ? 5 : [7, 6, 6][k]);
const h1: PuzzleDef = {
  id: 'h1', level: 5, name: 'Das Archiv der Stimmen', place: 'Archiv, Abspieltisch', view: 'h1', coins: 20, needs: [],
  goal: 'Ordne jeder Tonwalze zu, wer spricht, wo und wann.', learn: 'Aus Andeutungen schließen: Nicht jeder ist dort, wo er sonst immer ist.',
  init: d => ({ e: Array.from({ length: H1N[d] }, () => Array(H1S[d]).fill(-1)) }),
  op(d, op, a, c, df) {
    if (op === 'setz' && Array.isArray(a) && intIn(a[0], 0, d.e.length - 1) && intIn(a[1], 0, H1S[df] - 1) && intIn(a[2], 0, H1W(df, a[1]) - 1)) { d.e[a[0]][a[1]] = a[2]; c.sfx('click'); }
    if (op === 'pruef') { const w = d.e.map((r: number[], i: number) => r.every((v, k) => v === H1L[i][k])), n = w.filter(Boolean).length; if (n === w.length) return true; if (d.e.some((r: number[]) => r.includes(-1))) c.say('Einige Schilder sind noch leer. Der Schrank wartet.'); else c.say(df <= 2 ? `${n} von ${w.length} Walzen stehen im richtigen Fach.` : 'Der Schrank bleibt zu. Mindestens ein Schild stimmt nicht.'); c.sfx('deny'); }
  },
  onSolve(c) { c.say('Die Schilder klappen um, und das Fach dahinter springt auf. Darin liegt eine halbe Schablone aus Messing.'); c.give('schablone_a'); c.sfx('drawer'); },
  controls: (d, df) => [...d.e.flatMap((r: number[], i: number) => r.map((v, k) => ({ id: `w${i}${k}`, label: `Walze ${i + 1}: ${['Wer', 'Wo', 'Wann'][k]}`, value: v < 0 ? 'leer' : [PERS, ORTE, TAGE][k][v], buttons: [PERS, ORTE, TAGE][k].slice(0, H1W(df, k)).map((l, x) => ({ label: l, op: 'setz', a: [i, k, x] })) }))), { id: 'go', label: 'Schrank', buttons: [{ label: 'Zuordnung prüfen', op: 'pruef' }] }],
  hints: d => ['Höre oder lies jede Walze im Archiv. Niemand nennt seinen Namen, aber jeder verrät seinen Beruf und seinen Aufenthaltsort.', 'Achte auf die Umgebung, nicht auf den Beruf. Die Sängerin singt an diesem Tag nicht im Konzerthaus, und der Gärtner ist nicht bei seinen Pflanzen.' + (d ? ' Was am selben Tag sonst noch geschieht, verrät das Datum.' : ''), H1L.slice(0, H1N[d]).map((l, i) => `Walze ${i + 1}: ${PERS[l[0]]}, ${ORTE[l[1]]}${d ? ', ' + TAGE[l[2]].split(':')[0] : ''}.`).join(' ')],
  solve: d => [...H1L.slice(0, H1N[d]).flatMap((l, i) => l.slice(0, H1S[d]).map((v, k) => act('h1', 'setz', [i, k, v]))), act('h1', 'pruef')],
  spec: { clues: 'Fünf Tonwalzen mit Mitschrift; der Kalender der Stadt an der Archivwand.', solution: H1L.map((l, i) => `${i + 1}: ${PERS[l[0]]}, ${ORTE[l[1]]}, ${TAGE[l[2]]}`).join('; ') + '. Entdecker nur Person und Ort der ersten drei.', why: 'Beruf, Umgebung und Ereignis sind in jeder Walze eindeutig beschrieben.', alt: 'Ausschlussverfahren: Jede Person und jeder Ort kommt nur einmal vor.', errors: 'Bis „Normal“ wird die Zahl richtiger Walzen genannt; beliebig viele Versuche.', access: 'Alle Walzen liegen als Mitschrift vor und lassen sich ohne Ton lösen.', coop: 'Jede Person hört eine Walze und berichtet.', save: 'Alle Schilder.' },
};

// ------------------------------------------------------------------ H2 Die vier Erinnerungskammern
export const DINGE5 = ['Taschenuhr', 'Fahrkarte', 'Trillerpfeife', 'Gießkanne', 'Glasblüte', 'Samentüte', 'Stimmgabel', 'Notenblatt', 'Taktstock', 'Lupe', 'Sternkarte', 'Handspiegel'];
export const KAMMER = ['Kammer der Zeit', 'Kammer des Lichts', 'Kammer des Klangs', 'Kammer des Raums'];
export const H2K = [2, 2, 3, 3, 3];
export const H2L: number[][] = [[0, 1, 3, 4, 6, 7, 9, 10], [0, 1, 3, 4, 6, 7, 9, 10], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], [1, 5, 0, 3, 11, 4, 8, 6, 2, 10, 7, 9], [1, 5, 0, 3, 11, 4, 8, 6, 2, 10, 7, 9]];
const H2V: number[][] = [[0, 6, 3, 10, 1, 7, 9, 4], [4, 6, 0, 10, 1, 9, 3, 7], [4, 1, 8, 0, 11, 5, 6, 3, 10, 9, 2, 7], [0, 3, 8, 1, 4, 10, 6, 2, 5, 7, 9, 11], [6, 9, 4, 1, 0, 7, 11, 3, 10, 5, 8, 2]];
export const h2ok = (v: number[], d: Diff) => { const k = H2K[d]; return [0, 1, 2, 3].map(i => { const a = v.slice(i * k, i * k + k), b = H2L[d].slice(i * k, i * k + k); return d >= 3 ? a.every((x, j) => x === b[j]) : a.every(x => b.includes(x)); }); };
const h2: PuzzleDef = {
  id: 'h2', level: 5, name: 'Die vier Erinnerungskammern', place: 'Rings um den Kern', view: 'h2', coins: 20, needs: [],
  goal: 'Bring jedes Erinnerungsstück in die Kammer zurück, in die es gehört.', learn: 'Eine Beschreibung genau lesen, statt nach dem ersten Eindruck zu sortieren.',
  init: d => ({ v: [...H2V[d]] }),
  op(d, op, a, c, df) { if (op !== 'tausch' || !Array.isArray(a) || !intIn(a[0], 0, d.v.length - 1) || !intIn(a[1], 0, d.v.length - 1) || a[0] === a[1]) return; const vor = h2ok(d.v, df); [d.v[a[0]], d.v[a[1]]] = [d.v[a[1]], d.v[a[0]]]; c.sfx('glass'); const w = h2ok(d.v, df); if (w.every(Boolean)) return true; w.forEach((x, i) => { if (x && !vor[i] && df < 4) c.say(`Die ${KAMMER[i]} wird hell. Hier ist alles an seinem Platz.`); }); },
  onSolve(c) { c.say('In allen vier Kammern gehen die Lampen an. Für einen Augenblick riecht es nach Öl, nasser Erde, Kolophonium und Papier.'); c.sfx('chime'); },
  controls: (d, df) => d.v.map((v: number, i: number) => ({ id: 'p' + i, label: `${KAMMER[Math.floor(i / H2K[df])]}, Sockel ${(i % H2K[df]) + 1}`, value: DINGE5[v], buttons: d.v.flatMap((_: number, j: number) => (j === i ? [] : [{ label: `mit ${DINGE5[d.v[j]]} tauschen`, op: 'tausch', a: [i, j] }])) })),
  hints: d => ['An jeder Kammer steht ein Satz, den ein Bewohner dort hineingeschrieben hat. Er beschreibt genau, was auf den Sockeln lag.', d < 3 ? 'Zeit: Dinge vom Bahnhof. Licht: Dinge aus dem Garten. Klang: Dinge aus dem Konzerthaus. Raum: Dinge aus dem Observatorium.' : 'Nicht alles gehört dorthin, wo man es zuerst vermutet: Ilses Kammer enthält etwas zum Säen, Edgars Kammer etwas zum Hineinsehen, Claras Kammer etwas zum Pfeifen, Theas Kammer etwas zum Singen. Die Reihenfolge im Satz ist die von links nach rechts.', KAMMER.map((n, i) => `${n}: ${H2L[d].slice(i * H2K[d], i * H2K[d] + H2K[d]).map(x => DINGE5[x]).join(', ')}`).join('. ') + '.'],
  solve: (d, s) => { const v = [...(s.puzzles.h2?.d.v ?? H2V[d])], o: Action[] = []; H2L[d].forEach((x, i) => { const j = v.indexOf(x); if (j !== i && !h2ok(v, d).every(Boolean)) { o.push(act('h2', 'tausch', [i, j])); [v[i], v[j]] = [v[j], v[i]]; } }); return o; },
  spec: { clues: 'Je ein Satz über jeder Kammer.', solution: 'Bis „Normal“ nach Themen sortiert, Reihenfolge egal. Experte und Meister: Zeit Fahrkarte, Samentüte, Uhr; Licht Gießkanne, Handspiegel, Glasblüte; Klang Taktstock, Stimmgabel, Trillerpfeife; Raum Sternkarte, Notenblatt, Lupe.', why: 'Jeder Satz nennt die Dinge durch ihren Gebrauch; kein Ding passt auf zwei Beschreibungen.', alt: 'Bis „Experte“ leuchtet eine fertige Kammer auf und kann als Anker dienen.', errors: 'Tauschen ist jederzeit umkehrbar.', access: 'Dinge haben Namen und Formen; Tausch auch per Liste.', coop: 'Eine Person liest in der Kammer, die andere trägt.', save: 'Lage aller zwölf Dinge.' },
};

// ------------------------------------------------------------------ H3 Die mechanische Chronik
export const TATEN = ['Der erste Stein wird gesetzt', 'Die Planetenmaschine läuft', 'Der Plan der Treppe entsteht', 'Das Rosenfenster wird eingebaut', 'Die Empfangshalle öffnet', 'Die Stadt stimmt ab', 'Der letzte Zug fährt'];
export const TATJAHR = ['1917', '1925', 'August 1926', 'September 1926', 'Mai 1927', 'November 1927', 'Dezember 1927'];
export const H3T: number[][] = [[0, 1, 4, 6], [0, 1, 3, 4, 6], [0, 1, 3, 4, 5, 6], [0, 1, 2, 3, 4, 6], [0, 1, 2, 3, 4, 5, 6]];
const H3V: number[][] = [[4, 0, 6, 1], [3, 0, 6, 1, 4], [4, 1, 6, 0, 5, 3], [3, 1, 6, 0, 4, 2], [4, 1, 6, 0, 3, 2, 5]];
/** ab Experte dreht ein Hebel drei Platten weiter, sonst tauscht er zwei */
export const h3zug = (v: number[], i: number, d: Diff) => { const w = [...v]; if (d < 3) [w[i], w[i + 1]] = [w[i + 1], w[i]]; else [w[i], w[i + 1], w[i + 2]] = [w[i + 2], w[i], w[i + 1]]; return w; };
export const h3hebel = (d: Diff) => H3T[d].length - (d < 3 ? 1 : 2);
export const h3weg = (d: Diff, v: number[]): number[] => { const z = H3T[d].join(), q: [number[], number[]][] = [[v, []]], seen = new Set([v.join()]); for (let k = 0; k < q.length; k++) { const [a, p] = q[k]; if (a.join() === z) return p; for (let i = 0; i < h3hebel(d); i++) { const b = h3zug(a, i, d), s = b.join(); if (!seen.has(s)) { seen.add(s); q.push([b, [...p, i]]); } } } return []; };
const h3: PuzzleDef = {
  id: 'h3', level: 5, name: 'Die mechanische Chronik', place: 'Archiv, großes Buch aus Kupfer', view: 'h3', coins: 20, needs: [],
  goal: 'Bring die Platten der Stadtgeschichte in die richtige Reihenfolge.', learn: 'Ereignisse über ihre Beziehungen ordnen und einen mechanischen Zug vorausplanen.',
  init: d => ({ v: [...H3V[d]] }),
  op(d, op, a, c, df) { if (op !== 'hebel' || !intIn(a, 0, h3hebel(df) - 1)) return; d.v = h3zug(d.v, a, df); c.sfx('ratchet'); return d.v.join() === H3T[df].join(); },
  onSolve(c) { c.say('Die Chronik schlägt von selbst die letzte Seite auf. Sie ist leer. Aus dem Buchrücken fällt ein flaches Stück Messing.'); c.give('schablone_b'); c.sfx('page'); },
  controls: (d, df) => [{ id: 'r', label: 'Reihenfolge von links nach rechts', value: d.v.map((x: number) => TATEN[x] + (df === 0 ? ` (${TATJAHR[x]})` : '')).join(' – '), buttons: [] }, ...Array.from({ length: h3hebel(df) }, (_, i) => ({ id: 'h' + i, label: `Hebel ${i + 1}`, value: df < 3 ? `tauscht Platte ${i + 1} und ${i + 2}` : `schiebt Platte ${i + 1} bis ${i + 3} im Kreis weiter`, buttons: [{ label: 'Ziehen', op: 'hebel', a: i }] }))],
  hints: d => [d ? 'Neben dem Buch hängt ein Zettel mit Merksätzen. Er sagt, was vor und was nach etwas anderem geschah.' : 'Auf jeder Platte steht ein Datum.', d < 3 ? 'Der erste Stein steht ganz links, der letzte Zug ganz rechts. Jeder Hebel tauscht zwei Nachbarn.' : 'Bestimme zuerst die richtige Reihenfolge. Bring dann von links nach rechts eine Platte nach der anderen an ihren Platz; nur die letzten drei drehst du gemeinsam.', 'Reihenfolge: ' + H3T[d].map(x => TATEN[x]).join(', ') + `. Vom Anfangszustand aus: Hebel ${h3weg(d, H3V[d]).map(i => i + 1).join(', ')}.`],
  solve: (d, s) => h3weg(d, s.puzzles.h3?.d.v ?? H3V[d]).map(i => act('h3', 'hebel', i)),
  spec: { clues: 'Merksätze des Archivs neben dem Buch; Daten auf Schriftstücken früherer Level bestätigen sie.', solution: 'Erster Stein 1917, Planetenmaschine 1925, Treppenplan August 1926, Rosenfenster September 1926, Eröffnung Mai 1927, Abstimmung November 1927, letzter Zug Dezember 1927.', why: 'Die Merksätze lassen genau eine Reihenfolge zu.', alt: 'Als Entdecker stehen die Daten auf den Platten.', errors: 'Jeder Zug ist umkehrbar; die Prüfung läuft von selbst.', access: 'Platten tragen Text und Bild; Liste nennt die Wirkung jedes Hebels.', coop: 'Eine Person liest die Merksätze, die andere zieht.', save: 'Reihenfolge der Platten.' },
};

// ------------------------------------------------------------------ H4 Das Lichtnetzwerk
export const H4: { k: [number, number][]; g: number[] }[] = [
  { k: [[0, 0], [2, 0], [2, 2], [0, 2], [4, 2]], g: [1, 3, 5, 1, 2] },
  { k: [[4, 0], [1, 0], [1, 2], [3, 2], [4, 3], [2, 3], [0, 3]], g: [3, 4, 3, 1, 2, 2, 1] },
  { k: [[4, 4], [0, 4], [0, 2], [2, 2], [4, 1], [0, 0], [2, 0], [5, 0], [5, 2]], g: [3, 3, 4, 2, 1, 4, 4, 2, 1] },
  { k: [[0, 2], [0, 0], [0, 4], [3, 0], [3, 3], [2, 4], [4, 4], [2, 2], [6, 0], [6, 2], [6, 4], [1, 3]], g: [6, 3, 3, 5, 3, 3, 4, 2, 3, 2, 3, 1] },
  { k: [[3, 1], [1, 1], [3, 4], [1, 3], [6, 4], [6, 2], [6, 0], [0, 4], [5, 1], [4, 0], [0, 2], [0, 0], [4, 2], [2, 0]], g: [4, 2, 5, 1, 3, 3, 2, 3, 2, 3, 2, 3, 1, 4] }];
export const h4kanten = (d: Diff): [number, number][] => { const k = H4[d].k, e: [number, number][] = []; k.forEach((p, i) => { for (const w of [0, 1]) { let b = -1, bd = 99; k.forEach((q, j) => { const l = q[w] - p[w]; if (q[1 - w] === p[1 - w] && l > 0 && l < bd) { bd = l; b = j; } }); if (b >= 0) e.push([i, b]); } }); return e; };
export const h4kreuz = (d: Diff, a: [number, number], b: [number, number]) => { const k = H4[d].k, w = (e: number[]) => k[e[0]][1] === k[e[1]][1]; if (w(a) === w(b)) return false; const [x, y] = w(a) ? [a, b] : [b, a], X = k[y[0]][0], Y = k[x[0]][1]; const m = (p: number, q: number, v: number) => v > Math.min(p, q) && v < Math.max(p, q); return m(k[x[0]][0], k[x[1]][0], X) && m(k[y[0]][1], k[y[1]][1], Y); };
export const h4grad = (d: Diff, v: number[]) => { const e = h4kanten(d); return H4[d].k.map((_, i) => e.reduce((s, q, j) => s + (q.includes(i) ? v[j] : 0), 0)); };
export const h4ganz = (d: Diff, v: number[]) => { const e = h4kanten(d), seen = new Set([0]), st = [0]; while (st.length) { const a = st.pop()!; e.forEach((q, j) => { if (v[j] && q.includes(a)) { const b = q[0] === a ? q[1] : q[0]; if (!seen.has(b)) { seen.add(b); st.push(b); } } }); } return seen.size === H4[d].k.length; };
export const h4alle = (d: Diff, max = 2): number[][] => { const e = h4kanten(d), v = e.map(() => 0), o: number[][] = [], last = H4[d].k.map((_, i) => e.reduce((m, q, j) => (q.includes(i) ? j : m), -1)); const rec = (j: number, r: number[]) => { if (o.length >= max) return; if (j === e.length) { if (r.every(x => !x) && h4ganz(d, v)) o.push([...v]); return; } const [a, b] = e[j]; for (let n = 0; n <= 2; n++) { if (n > r[a] || n > r[b] || (n && e.some((q, k) => k < j && v[k] && h4kreuz(d, q, e[j])))) break; v[j] = n; const R = [...r]; R[a] -= n; R[b] -= n; if (![a, b].some(c => last[c] === j && R[c])) rec(j + 1, R); } v[j] = 0; }; rec(0, H4[d].g); return o; };
const KN = (i: number) => 'Kristall ' + String.fromCharCode(65 + i);
const h4: PuzzleDef = {
  id: 'h4', level: 5, name: 'Das Lichtnetzwerk', place: 'Kristalltafel am Kern', view: 'h4', coins: 30, needs: ['h1', 'h2'],
  goal: 'Verbinde alle Kristalle mit Lichtstrahlen zu einem einzigen Netz.', learn: 'Zwingende Schritte erkennen: Wo gibt es nur eine Möglichkeit?',
  init: d => ({ v: h4kanten(d).map(() => 0) }),
  op(d, op, a, c, df) {
    const e = h4kanten(df); if (op === 'leeren') { d.v = e.map(() => 0); c.sfx('click'); return; } if (op !== 'strahl' || !intIn(a, 0, e.length - 1)) return;
    if (!d.v[a] && e.some((q, j) => d.v[j] && h4kreuz(df, q, e[a]))) { c.say('Zwei Strahlen würden sich kreuzen. Das Licht löscht sich dort aus.'); c.sfx('deny'); return; }
    d.v[a] = (d.v[a] + 1) % 3; c.sfx('glass'); return h4grad(df, d.v).every((x, i) => x === H4[df].g[i]) && h4ganz(df, d.v);
  },
  onSolve(c) { c.say('Das Netz schließt sich. Von Kristall zu Kristall läuft Licht den Kern hinauf, drei Stockwerke hoch.'); c.sfx('power'); },
  controls: (d, df) => { const g = h4grad(df, d.v); return [...h4kanten(df).map(([a, b], i) => ({ id: 's' + i, label: `${KN(a)} (${g[a]} von ${H4[df].g[a]}) bis ${KN(b)} (${g[b]} von ${H4[df].g[b]})`, value: ['kein Strahl', 'ein Strahl', 'zwei Strahlen'][d.v[i]], buttons: [{ label: 'Weiterschalten', op: 'strahl', a: i }] })), { id: 'x', label: 'Tafel', buttons: [{ label: 'Alle Strahlen löschen', op: 'leeren' }] }]; },
  hints: d => ['Die Zahl im Kristall sagt, wie viele Strahlen dort insgesamt ankommen müssen. Zwischen zwei Kristallen dürfen höchstens zwei verlaufen, Strahlen kreuzen sich nie, und am Ende hängt alles zusammen.', 'Beginne dort, wo es keine Wahl gibt: ' + (d === 0 ? 'Der Kristall mit der 2 hat nur einen einzigen Nachbarn.' : 'bei Kristallen mit nur einem Nachbarn und bei Zahlen, die alle Nachbarn voll ausschöpfen.'), 'Strahlen: ' + h4alle(d, 1)[0].flatMap((n, i) => (n ? [`${h4kanten(d)[i].map(x => String.fromCharCode(65 + x)).join('–')} ${n}-mal`] : [])).join(', ') + '.'],
  solve: d => [act('h4', 'leeren'), ...h4alle(d, 1)[0].flatMap((n, i) => rep(n, act('h4', 'strahl', i)))],
  spec: { clues: 'Zahlen in den Kristallen, Regeltafel daneben.', solution: 'Genau ein Netz je Grad, siehe dritter Tipp (Zählung A, B, C … in Reihenfolge der Tafelbeschriftung).', why: 'Mit einem Suchprogramm geprüft: Jede Tafel hat genau eine Lösung.', alt: 'Verschiedene Einstiege möglich, das Ergebnis ist eindeutig.', errors: 'Jeder Strahl lässt sich weiterschalten oder alles löschen.', access: 'Zahl der Strahlen als Linienzahl, nicht nur als Helligkeit; vollständig über die Liste lösbar.', coop: 'Zwei Personen beginnen an verschiedenen Ecken.', save: 'Alle Strahlen.' },
};

// ------------------------------------------------------------------ H5 Resonanz des Kerns
export const H5T: number[][] = [[2, 1], [1, 2, 1], [2, 0, 3], [2, 3, 1, 2], [2, -1, 3, -2]]; export const H5K = [1, 2, 3, 5];
export const h5kurve = (v: number[], x: number) => v.reduce((s, a, i) => s + a * Math.sin(2 * Math.PI * H5K[i] * x), 0);
export const H5X = [1, 2, 3, 5, 6, 7, 9, 10, 11].map(i => i / 12);
const h5: PuzzleDef = {
  id: 'h5', level: 5, name: 'Die Resonanz des Kerns', place: 'Resonanzpult vor dem Kern', view: 'h5', coins: 30, needs: ['h4'],
  goal: 'Mische die Grundtöne, bis deine Welle genau auf der Welle des Kerns liegt.', learn: 'Jede Welle ist eine Summe einfacher Wellen.',
  init: d => ({ v: H5T[d].map(() => 0) }),
  op(d, op, a, c, df) { if (op !== 'reg' || !Array.isArray(a) || !intIn(a[0], 0, d.v.length - 1) || (a[1] !== 1 && a[1] !== -1)) return; const n = d.v[a[0]] + a[1]; if (n > 3 || n < (df === 4 ? -3 : 0)) return; d.v[a[0]] = n; c.sfx('click'); c.ev.push({ e: 'ton', x: [...d.v] }); return d.v.join() === H5T[df].join(); },
  onSolve(c) { c.say('Beide Wellen decken sich. Der Boden summt, sehr tief und sehr ruhig, und der Kern summt zurück.'); c.sfx('power'); },
  controls: (d, df) => [{ id: 'k', label: 'Welle des Kerns an neun Messpunkten', value: H5X.map(x => h5kurve(H5T[df], x).toFixed(1).replace('.', ',')).join(' | '), buttons: [] }, { id: 'm', label: 'Deine Welle an denselben Punkten', value: H5X.map(x => h5kurve(d.v, x).toFixed(1).replace('.', ',')).join(' | '), buttons: [] }, ...d.v.map((v: number, i: number) => ({ id: 'r' + i, label: `Ton ${i + 1}: ${H5K[i]} ${H5K[i] === 1 ? 'Schwingung' : 'Schwingungen'} je Umlauf`, value: `Stärke ${v}` + (v < 0 ? ' (umgepolt)' : ''), buttons: [{ label: 'schwächer', op: 'reg', a: [i, -1] }, { label: 'stärker', op: 'reg', a: [i, 1] }] }))],
  hints: d => ['Die blaue Welle gehört dem Kern, die goldene dir. Jeder Regler fügt eine einfache Schwingung hinzu, langsam oder schnell.', 'Beginne mit dem langsamsten Ton: Er bestimmt den großen Bogen. Die schnellen Töne machen nur die kleinen Zacken.' + (d === 2 ? ' Einer der Töne wird gar nicht gebraucht.' : d === 4 ? ' Zwei Töne müssen umgepolt sein, also unter null stehen.' : ''), 'Stärken von oben nach unten: ' + H5T[d].join(', ') + '.'],
  solve: (d, s) => { const v = s.puzzles.h5?.d.v ?? H5T[d].map(() => 0); return H5T[d].flatMap((t, i) => rep(Math.abs(t - v[i]), act('h5', 'reg', [i, Math.sign(t - v[i])]))); },
  spec: { clues: 'Die Welle des Kerns als Kurve und als Messwerte.', solution: H5T.map((t, i) => `Grad ${i + 1}: ${t.join('/')}`).join('; ') + '.', why: 'Schwingungen verschiedener Geschwindigkeit lassen sich nicht gegenseitig ersetzen, deshalb gibt es nur eine Mischung.', alt: 'Mit den Messwerten rechnerisch lösbar, mit der Kurve nach Augenmaß, mit Ton nach Gehör.', errors: 'Regler sind frei beweglich.', access: 'Neun Messwerte in der Liste; Hören ist nicht nötig.', coop: 'Jede Person übernimmt einen Regler.', save: 'Alle Regler.' },
};

// ------------------------------------------------------------------ H6 Das Modell der Stadt
/** Wärme je Viertel in Teilen; Regeln mit Prüffunktion, w = [Empfang, Gärten, Konzerthaus, Observatorium, Wohnviertel] */
export const H6L = [10, 30, 20, 15, 25]; const H6F = [[0, 4], [0], [], [], []];
type R6 = { t: string; ok: (w: number[]) => boolean };
const R6A: R6[] = [{ t: 'Die Gärten brauchen so viel wie Empfang und Konzerthaus zusammen.', ok: w => w[1] === w[0] + w[2] }, { t: 'Das Konzerthaus braucht doppelt so viel wie der Empfang.', ok: w => w[2] === 2 * w[0] }, { t: 'Das Observatorium braucht halb so viel wie die Gärten.', ok: w => 2 * w[3] === w[1] }];
export const H6R: R6[][] = [
  R6A, R6A, [...R6A, { t: 'Das Wohnviertel braucht 5 Teile mehr als das Konzerthaus.', ok: w => w[4] === w[2] + 5 }],
  [R6A[0], R6A[2], { t: 'Das Wohnviertel braucht so viel wie Empfang und Observatorium zusammen.', ok: w => w[4] === w[0] + w[3] }, { t: 'Empfang und Wohnviertel brauchen zusammen so viel wie Konzerthaus und Observatorium.', ok: w => w[0] + w[4] === w[2] + w[3] }],
  [{ t: 'Kein Viertel bekommt genauso viel wie ein anderes.', ok: w => new Set(w).size === 5 }, { t: 'Der Empfang braucht am wenigsten, die Gärten am meisten.', ok: w => w.every((x, i) => (i === 0 || x > w[0]) && (i === 1 || x < w[1])) }, { t: 'Empfang und Wohnviertel brauchen zusammen so viel wie Konzerthaus und Observatorium.', ok: w => w[0] + w[4] === w[2] + w[3] }, { t: 'Konzerthaus und Wohnviertel brauchen zusammen dreimal so viel wie das Observatorium.', ok: w => w[2] + w[4] === 3 * w[3] }, { t: 'Das Konzerthaus braucht mehr als das Observatorium.', ok: w => w[2] > w[3] }, { t: 'Jedes Viertel braucht mindestens 10 Teile.', ok: w => w.every(x => x >= 10) }]];
export const h6alle = (d: Diff) => { const o: number[][] = []; for (let a = 0; a <= 50; a += 5) for (let b = 0; b <= 50; b += 5) for (let c = 0; c <= 50; c += 5) for (let e = 0; e <= 50; e += 5) { const w = [a, b, c, e, 100 - a - b - c - e]; if (w[4] < 0 || w[4] > 50 || H6F[d].some(i => w[i] !== H6L[i])) continue; if (H6R[d].every(r => r.ok(w))) o.push(w); } return o; };
const h6: PuzzleDef = {
  id: 'h6', level: 5, name: 'Das Modell der Stadt', place: 'Aussichtsplattform über der Stadt', view: 'h6', coins: 30, needs: ['h3'],
  goal: 'Verteile die Wärme des Grabens so, dass jedes Viertel genug hat und nichts zu viel entnommen wird.', learn: 'Mehrere Bedingungen gleichzeitig erfüllen und mit einer Grenze auskommen.',
  init: d => ({ w: H6L.map((x, i) => (H6F[d].includes(i) ? x : 0)) }),
  op(d, op, a, c, df) {
    if (op === 'ventil' && Array.isArray(a) && intIn(a[0], 0, 4) && (a[1] === 1 || a[1] === -1)) { if (H6F[df].includes(a[0])) { c.say('Dieses Ventil ist verplombt. Der Wert stimmt schon.'); c.sfx('deny'); return; } const n = d.w[a[0]] + 5 * a[1]; if (n < 0 || n > 50) return; d.w[a[0]] = n; c.sfx('valve'); }
    if (op === 'pruef') { const s = d.w.reduce((x: number, y: number) => x + y, 0), w = H6R[df].map(r => r.ok(d.w)); if (s === 100 && w.every(Boolean)) return true; c.say(s > 100 ? `Zusammen ${s} Teile. Der Graben gibt nur 100 her. Genau daran ist es damals gescheitert.` : s < 100 ? `Zusammen ${s} Teile. Es bleiben ${100 - s} übrig, die irgendwo fehlen.` : df <= 2 ? `Die Summe stimmt. Nicht erfüllt: „${H6R[df][w.indexOf(false)].t}“` : 'Die Summe stimmt, aber nicht jedes Viertel hat, was es braucht.'); c.sfx('deny'); }
  },
  onSolve(c) { c.say('Im Modell gehen die Lichter an, Viertel für Viertel. Der Zeiger am Rand bleibt genau auf 100 stehen und keinen Strich darüber.'); c.sfx('chime'); },
  controls: (d, df) => [...VIERTEL.map((n, i) => ({ id: 'v' + i, label: n, value: d.w[i] + ' Teile' + (H6F[df].includes(i) ? ' (verplombt)' : ''), buttons: H6F[df].includes(i) ? [] : [{ label: '5 weniger', op: 'ventil', a: [i, -1] }, { label: '5 mehr', op: 'ventil', a: [i, 1] }] })), { id: 's', label: 'Summe', value: d.w.reduce((a: number, b: number) => a + b, 0) + ' von 100', buttons: [{ label: 'Wärme freigeben', op: 'pruef' }] }],
  hints: d => ['Der Graben gibt im Jahr 100 Teile Wärme her, nicht mehr. Die Tafel am Modell nennt, was die Viertel untereinander verbindet.', d < 3 ? 'Rechne alles in Einheiten des Empfangs: Konzerthaus zwei, Gärten drei, Observatorium anderthalb.' : d === 3 ? 'Setze die beiden Sätze über das Wohnviertel gleich: Dann ist das Konzerthaus genau doppelt so groß wie der Empfang.' : 'Aus den beiden Summen folgt: Das Wohnviertel hat 10 Teile mehr als das Observatorium, oder ein anderes Vielfaches. Der Empfang ist der kleinste Wert, und 10 ist erlaubt.', VIERTEL.map((n, i) => `${n} ${H6L[i]}`).join(', ') + '.'],
  solve: (d, s) => { const w = s.puzzles.h6?.d.w ?? H6L.map((x, i) => (H6F[d].includes(i) ? x : 0)); return [...H6L.flatMap((t, i) => rep(Math.abs(t - w[i]) / 5, act('h6', 'ventil', [i, Math.sign(t - w[i])]))), act('h6', 'pruef')]; },
  spec: { clues: 'Bedarfstafel am Modell; Theas lange Rechnung aus Level 4 erklärt die Grenze.', solution: VIERTEL.map((n, i) => `${n} ${H6L[i]}`).join(', ') + ' Teile.', why: 'Die Bedingungen lassen in Schritten von 5 genau eine Verteilung mit der Summe 100 zu.', alt: 'Rechnen mit Einheiten oder schrittweises Annähern mit Rückmeldung bis „Normal“.', errors: 'Zu viel oder zu wenig wird erklärt; keine Folgen.', access: 'Alle Werte als Zahl; keine Farbe nötig.', coop: 'Jede Person vertritt ein Viertel.', save: 'Alle Ventile.' },
};

// ------------------------------------------------------------------ H7 Das letzte Vermächtnis
export const GITTER = [{ n: 4, t: 'DASMEERGIBTGERNE', l: [4, 5, 7, 15] }, { n: 6, t: 'NEHMTNURSOVIELWIEDASMEEREUCHGERNGIBT', l: [5, 12, 18, 19, 21, 24, 25, 26, 29] }];
export const h7g = (d: Diff) => GITTER[d < 2 ? 0 : 1];
/** Felder der Schablone nach r Vierteldrehungen im Uhrzeigersinn, vorher ggf. gewendet */
export const h7loch = (n: number, l: number[], r: number, w: boolean) => l.map(p => { let x = p % n, y = Math.floor(p / n); if (w) x = n - 1 - x; for (let i = 0; i < r; i++) [x, y] = [n - 1 - y, x]; return y * n + x; }).sort((a, b) => a - b);
export const H7O = [[0, 1, 2, 3], [1, 2, 3, 0], [2, 3, 0, 1], [3, 2, 1, 0], [2, 1, 0, 3]]; export const H7W = [false, false, false, false, true];
export const h7text = (d: Diff) => { const g = h7g(d), z = Array(g.n * g.n).fill(''); let k = 0; for (const r of H7O[d]) for (const p of h7loch(g.n, g.l, r, H7W[d])) z[p] = g.t[k++]; return z as string[]; };
export const h7lies = (d: Diff, r: number, w: boolean) => { const z = h7text(d), g = h7g(d); return h7loch(g.n, g.l, r, w).map(p => z[p]).join(''); };
const h7: PuzzleDef = {
  id: 'h7', level: 5, name: 'Das letzte Vermächtnis', place: 'Kabinett der Gründerin', view: 'h7', coins: 30, needs: ['h1', 'h3'], needItems: ['schablone'],
  goal: 'Lies mit der Messingschablone die Botschaft der Gründerin.', learn: 'Eine Drehschablone: Derselbe Gegenstand zeigt in jeder Lage etwas anderes.',
  init: () => ({ da: false, r: 0, w: false, z: [] }), onReset(d, c) { if (d.da) { const k = c.s.archive.indexOf('schablone'); if (k >= 0) c.s.archive.splice(k, 1); if (!c.has('schablone')) c.s.inv.push('schablone'); } },
  op(d, op, a, c, df) {
    if (op === 'schablone') { if (d.da) return; if (!c.has('schablone')) { c.say(c.has('schablone_a') || c.has('schablone_b') ? 'Es fehlt die vollständige Schablone. Zwei Hälften lassen sich im Inventar zusammensetzen.' : 'Auf dem Brief liegt ein leerer Messingrahmen. Hier fehlt etwas.'); return; } c.drop('schablone'); d.da = true; c.sfx('insert'); return; }
    if (!d.da) { c.say('Ohne Schablone ist es nur ein Quadrat voller Buchstaben.'); return; }
    if (op === 'dreh' && (a === 1 || a === -1)) { d.r = mod(d.r + a, 4); c.sfx('ratchet'); } if (op === 'wende') { d.w = !d.w; c.sfx('page'); } if (op === 'loesch') { d.z = []; c.sfx('click'); }
    if (op === 'merk') { if (d.z.length >= 4) d.z = []; d.z.push([d.r, d.w]); c.sfx('click'); if (d.z.length === 4) { if (d.z.map(([r, w]: [number, boolean]) => h7lies(df, r, w)).join('') === h7g(df).t) return true; c.say('Vier Zeilen, aber noch kein Satz. Der Rahmen gibt nicht nach.'); c.sfx('deny'); } }
  },
  onSolve(c, _d, df) { c.doc('vermaechtnis'); c.say(df < 2 ? '„Das Meer gibt gerne.“ Der Rahmen klappt auf, und darunter liegt ein Brief.' : '„Nehmt nur so viel, wie das Meer euch gern gibt.“ Der Rahmen klappt auf, und darunter liegt ein Brief.'); c.sfx('drawer'); },
  controls: (d, df) => (!d.da ? [{ id: 's', label: 'Leerer Rahmen', buttons: [{ label: 'Schablone einlegen', op: 'schablone' }] }] : [{ id: 'l', label: 'Durch die Löcher zu lesen', value: h7lies(df, d.r, d.w).split('').join(' '), buttons: [{ label: 'Links drehen', op: 'dreh', a: -1 }, { label: 'Rechts drehen', op: 'dreh', a: 1 }, { label: 'Wenden', op: 'wende' }, { label: 'Zeile übernehmen', op: 'merk' }] }, { id: 'z', label: 'Übernommene Zeilen', value: d.z.map(([r, w]: [number, boolean]) => h7lies(df, r, w)).join(' / ') || 'keine', buttons: [{ label: 'Zeilen löschen', op: 'loesch' }] }]),
  status: (d, df) => (d.da ? `${d.z.length} von 4 Zeilen, Lage ${d.r + 1}, ${d.w ? 'gewendet' : 'Vorderseite'}, Grad ${df + 1}` : ''),
  hints: d => ['Die Schablone besteht aus zwei Hälften: Eine liegt hinter dem Archivschrank, die andere steckt in der Chronik. Setze sie im Inventar zusammen und lege sie in den Rahmen.', 'In jeder der vier Lagen zeigen die Löcher ein Stück des Satzes. Suche zuerst die Lage, deren Buchstaben wie ein Satzanfang klingen: „' + h7g(d).t.slice(0, d < 2 ? 3 : 5) + ' …“' + (d === 4 ? ' Zeigt keine Lage etwas Lesbares, liegt die Schablone falsch herum.' : ''), `Der Satz lautet: ${d < 2 ? 'Das Meer gibt gerne.' : 'Nehmt nur so viel, wie das Meer euch gern gibt.'} Übernimm die Lagen in dieser Reihenfolge: ${H7O[d].map(r => r + 1).join(', ')}${H7W[d] ? ', Schablone gewendet' : ''}. Lage 1 ist die Lage direkt nach dem Einlegen.`],
  solve: (d, s) => { const q = s.puzzles.h7?.d ?? { da: false, r: 0, w: false, z: [] }, o: Action[] = q.da ? [act('h7', 'loesch')] : s.inv.includes('schablone') ? [act('h7', 'schablone')] : [{ t: 'combine', x: 'schablone_a', y: 'schablone_b' }, act('h7', 'schablone')]; if (q.w !== H7W[d]) o.push(act('h7', 'wende')); let r = q.r; for (const t of H7O[d]) { const k = ringStep(r, t, 4); o.push(...rep(Math.abs(k), act('h7', 'dreh', Math.sign(k))), act('h7', 'merk')); r = t; } return o; },
  spec: { clues: 'Buchstabenquadrat im Rahmen; Zettel „Erst drehen, dann lesen“; Text der Schablone.', solution: 'Entdecker, Anfänger: DAS MEER GIBT GERNE. Sonst: NEHMT NUR SO VIEL WIE DAS MEER EUCH GERN GIBT. Lagen: ' + H7O.map((o, i) => `Grad ${i + 1}: ${o.map(x => x + 1).join('-')}${H7W[i] ? ' gewendet' : ''}`).join('; ') + '.', why: 'Vier Lagen decken jedes Feld genau einmal ab; nur eine Reihenfolge ergibt den Satz.', alt: 'Der Satz lässt sich auch aus Bruchstücken erraten und rückwärts prüfen.', errors: 'Zeilen lassen sich löschen; Drehen kostet nichts.', access: 'Die Liste liest die sichtbaren Buchstaben vor; kein feines Zielen nötig.', coop: 'Eine Person dreht, die andere schreibt mit.', save: 'Schablone, Lage und Zeilen.' },
};

// ------------------------------------------------------------------ H8 Finale in fünf Phasen
export const PHASEN = ['Zeit', 'Licht', 'Klang', 'Raum', 'Erkenntnis'];
/** Phase 1: vier Stadtuhren in 5-Minuten-Schritten (0–11); Hebel verstellen je zwei Uhren */
export const Z1U = [2, 2, 3, 4, 4]; export const Z1Z = [0, 5, 9, 7];
export const Z1H: number[][][] = [[[1, 0], [0, 1]], [[1, 1], [0, 1]], [[1, 1, 0], [0, 1, 1], [0, 0, 1]], [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, 1]], [[1, 1, 0, 0], [0, 1, -1, 0], [0, 0, 1, 1], [1, 0, 0, 0]]];
export const Z1V = [[9, 2], [8, 3], [10, 2, 5], [9, 3, 6, 10], [9, 8, 2, 4]];
export const z1fertig = (d: Diff, u: number[]) => u.every((v, i) => v === Z1Z[i]);
export const z1loesung = (d: Diff, u: number[]): number[] => { const H = Z1H[d], n = H.length; const rec = (i: number, v: number[], k: number[]): number[] | null => { if (i === n) return z1fertig(d, v) ? k : null; for (const x of [0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 6]) { const r = rec(i + 1, v.map((q, j) => mod(q + x * H[i][j], 12)), [...k, x]); if (r) return r; } return null; }; return rec(0, u, []) ?? []; };
/** Phase 2: drei Farbringe mit sechs Feldern, darunter sechs Kristalle */
export const F2 = [[0, 0, 0, 1, 1, 0], [0, 0, 0, 1, 1, 1], [0, 1, 1, 1, 0, 1]]; export const F2N = ['Rot', 'Grün', 'Blau'];
export const F2Z = [[2, 0, 0], [2, 4, 0], [2, 4, 1], [5, 2, 4], [1, 4, 3]]; export const F2R = [1, 2, 3, 3, 3];
export const FARBE = ['dunkel', 'Rot', 'Grün', 'Gelb', 'Blau', 'Magenta', 'Cyan', 'Weiß'];
export const f2bild = (o: number[]) => Array.from({ length: 6 }, (_, i) => F2.reduce((s, r, k) => s + (r[mod(i - o[k], 6)] << k), 0));
/** ab Experte nimmt Rot den grünen Ring mit, bei Meister Blau den roten rückwärts */
export const f2dreh = (d: Diff, o: number[], k: number, a: number) => { const v = [...o]; v[k] = mod(v[k] + a, 6); if (d >= 3 && k === 0) v[1] = mod(v[1] + a, 6); if (d === 4 && k === 2) v[0] = mod(v[0] - a, 6); return v; };
export const f2loesung = (d: Diff, o: number[]) => { const q: [number[], [number, number][]][] = [[o, []]], seen = new Set([o.join()]), z = F2Z[d].join(); for (let i = 0; i < q.length; i++) { const [v, p] = q[i]; if (v.join() === z) return p; for (let k = 0; k < F2R[d]; k++) for (const a of [1, -1]) { const w = f2dreh(d, v, k, a), s = w.join(); if (!seen.has(s)) { seen.add(s); q.push([w, [...p, [k, a]]]); } } } return []; };
/** Phase 3: Der Kern ruft, die Stadt antwortet. Töne 0–4 */
export const T3 = [[2, 0, 4], [0, 2, 1, 4], [1, 3, 0, 4, 2], [0, 1, 4, 2, 3], [3, 0, 1, 4, 1, 2]]; export const T3N = [1, 2, 3, 3, 3];
export const T3REGEL = ['Antworte genau so, wie der Kern ruft.', 'Antworte rückwärts: Der letzte Ton des Rufs ist dein erster.', 'Antworte rückwärts: Der letzte Ton des Rufs ist dein erster.', 'Antworte als Spiegel im Wasser: Was oben ist, wird unten. Die Mitte bleibt.', 'Antworte rückwärts und als Spiegel im Wasser zugleich.'];
export const t3ruf = (d: Diff, r: number) => { const t = T3[d], n = t.length - (T3N[d] - 1 - r); return t.slice(0, Math.max(3, n)).map(x => mod(x + (d ? r : 0), 5)); };
export const t3antwort = (d: Diff, r: number) => { let t = t3ruf(d, r); if (d === 1 || d === 2 || d === 4) t = [...t].reverse(); if (d >= 3) t = t.map(x => 4 - x); return t; };
/** Phase 4: Kristalle im 3×3×3-Gerüst, drei Schatten. Feld = x + 3·Höhe + 9·Tiefe */
export const K4 = [[5, 10, 24], [8, 12, 19], [5, 15, 19, 24], [1, 9, 16, 21, 23], [5, 7, 9, 20, 21, 25]];
export const k4schatten = (l: number[]) => { const f = Array(9).fill(false), o = Array(9).fill(false), s = Array(9).fill(false); for (const q of l) { const x = q % 3, y = Math.floor(q / 3) % 3, z = Math.floor(q / 9); f[x + 3 * y] = true; o[x + 3 * z] = true; s[z + 3 * y] = true; } return { vorn: f as boolean[], oben: o as boolean[], seite: s as boolean[] }; };
/** Phase 5: vier Splitter in vier Fassungen, dann die eigene Antwort in Lichtsprache */
export const E5L = [[0, 1, 2, 3], [0, 1, 2, 3], [2, 0, 3, 1], [1, 3, 0, 2], [3, 0, 2, 1]]; export const E5A = [[1, 2], [1, 2], [1, 2, 2, 1, 2], [1, 2, 2, 1, 2], [1, 2, 2, 1, 2]];
const E5T = ['Ich vergehe und bin doch der Grund, warum ihr hier seid.', 'Ich brauche Dunkelheit, damit man mich bemerkt.', 'Man kann mich nicht festhalten, nur beantworten.', 'Ich ändere mich, sobald du einen Schritt zur Seite gehst.'];
export const E5Q = (d: Diff) => E5L[d].map(k => (d < 2 ? PHASEN[k] + ': ' : '') + E5T[k]);
const anf = (d: Diff, ph: number): any => [{ u: [...Z1V[d]] }, { o: [0, 0, 0] }, { r: 0, e: [] }, { k: [] }, { f: [-1, -1, -1, -1], a: [] }][ph];
const setze = (d: any, df: Diff, ph: number) => { for (const k of ['u', 'o', 'r', 'e', 'k', 'f', 'a']) delete d[k]; Object.assign(d, anf(df, ph)); d.ph = ph; };
const p8loes = (df: Diff, d: any): Action[] => { const A = (op: string, a?: any) => act('h8', op, a);
  if (d.ph === 0) return z1loesung(df, d.u).flatMap((n, i) => rep(Math.abs(n), A('uhr', [i, Math.sign(n)])));
  if (d.ph === 1) return f2loesung(df, d.o).map(([k, a]) => A('ring', [k, a]));
  if (d.ph === 2) { const o: Action[] = d.e.length ? [A('neu')] : []; for (let r = d.r; r < T3N[df]; r++) o.push(...t3antwort(df, r).map(t => A('ton', t))); return o; }
  if (d.ph === 3) return [...d.k.filter((q: number) => !K4[df].includes(q)), ...K4[df].filter(q => !d.k.includes(q))].map((q: number) => A('kristall', q));
  const o: Action[] = []; E5L[df].forEach((k, i) => { if (d.f[i] !== k) o.push(A('splitter', [i, k])); }); if (d.a.length) o.push(A('dunkel')); o.push(...E5A[df].map(x => A('licht', x))); return o; };
const h8: PuzzleDef = {
  id: 'h8', level: 5, name: 'Der Pulsschlag von Abyssia', place: 'Am Kern', view: 'h8', coins: 50, needs: ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'h7'],
  goal: 'Erwecke den Kern in fünf Schritten: Zeit, Licht, Klang, Raum, Erkenntnis.', learn: 'Alles Gelernte zusammenführen.',
  init: d => { const q: any = { ph: 0 }; setze(q, d, 0); return q; },
  op(d, op, a, c, df) {
    const weiter = () => { if (d.ph === 4) return true; const n = d.ph + 1; c.say(['Alle Uhren zeigen denselben Augenblick. Ein Schlag geht durch den Kern.', 'Sechs Farben, ein Licht. Der zweite Schlag.', 'Frage und Antwort. Der dritte Schlag.', 'Drei Schatten, ein Körper. Der vierte Schlag. Jetzt wartet der Kern auf dich.'][d.ph]); c.sfx('power'); c.ev.push({ e: 'phase', n }); setze(d, df, n); };
    if (d.ph === 0 && op === 'uhr' && Array.isArray(a) && intIn(a[0], 0, Z1H[df].length - 1) && (a[1] === 1 || a[1] === -1)) { d.u = d.u.map((v: number, i: number) => mod(v + a[1] * Z1H[df][a[0]][i], 12)); c.sfx('ratchet'); if (z1fertig(df, d.u)) return weiter(); }
    if (d.ph === 1 && op === 'ring' && Array.isArray(a) && intIn(a[0], 0, F2R[df] - 1) && (a[1] === 1 || a[1] === -1)) { d.o = f2dreh(df, d.o, a[0], a[1]); c.sfx('glass'); if (d.o.join() === F2Z[df].join()) return weiter(); }
    if (d.ph === 2) { if (op === 'neu') { d.e = []; c.sfx('click'); } if (op === 'ton' && intIn(a, 0, 4)) { const z = t3antwort(df, d.r); d.e.push(a); c.ev.push({ e: 'note', n: a }); if (d.e.length === z.length) { if (d.e.join() === z.join()) { d.r++; d.e = []; if (d.r >= T3N[df]) return weiter(); c.say('Der Kern ruft weiter.'); c.sfx('chime'); } else { d.e = []; c.say('Der Kern wartet einen Augenblick und ruft noch einmal genauso.'); c.sfx('deny'); } } } }
    if (d.ph === 3 && op === 'kristall' && intIn(a, 0, 26)) { const i = d.k.indexOf(a); if (i >= 0) d.k.splice(i, 1); else if (d.k.length >= K4[df].length) { c.say(`Es gibt nur ${K4[df].length} Kristalle. Nimm zuerst einen heraus.`); return; } else d.k.push(a); c.sfx('glass'); if (d.k.length === K4[df].length && JSON.stringify(k4schatten(d.k)) === JSON.stringify(k4schatten(K4[df]))) return weiter(); }
    if (d.ph === 4) {
      if (op === 'splitter' && Array.isArray(a) && intIn(a[0], 0, 3) && intIn(a[1], 0, 3)) { const j = d.f.indexOf(a[1]); if (j >= 0) d.f[j] = -1; d.f[a[0]] = a[1]; c.sfx('insert'); if (!d.f.includes(-1)) c.say(d.f.join() === E5L[df].join() ? 'Alle vier Splitter leuchten. In der Mitte bleibt eine fünfte Fassung leer. Davor hängt eine Signallampe.' : 'Die Splitter bleiben matt. Mindestens zwei sitzen in der falschen Fassung.'); }
      if (op === 'dunkel') { d.a = []; c.sfx('click'); }
      if (op === 'licht' && (a === 1 || a === 2)) { if (d.f.join() !== E5L[df].join()) { c.say('Die Lampe bleibt dunkel. Erst müssen die vier Splitter leuchten.'); return; } d.a.push(a); c.ev.push({ e: 'blink', n: a }); const z = E5A[df]; if (d.a.some((x: number, i: number) => x !== z[i])) { d.a = []; c.say('Der Kern versteht das nicht. Er wiederholt seine Frage: dreimal kurz, zweimal lang.'); c.sfx('deny'); return; } if (d.a.length === z.length) return true; }
    }
  },
  onSolve(c) { c.say('Du hast geantwortet. Der Kern atmet ein, zum ersten Mal seit hundert Jahren, und überall in der Stadt geht Licht an.'); c.sfx('power'); c.s.flags.herz = true; c.ev.push({ e: 'transform' }); },
  controls(d, df) {
    const b = (label: string, op: string, a?: any) => ({ label, op, a }); const P0 = { id: 'ph', label: `Phase ${d.ph + 1} von 5`, value: PHASEN[d.ph], buttons: [] };
    if (d.ph === 0) return [P0, ...d.u.map((v: number, i: number) => ({ id: 'u' + i, label: 'Uhr ' + VIERTEL[i], value: `Minute ${v * 5}`, buttons: [] })), ...Z1H[df].map((h, i) => ({ id: 'h' + i, label: `Hebel ${i + 1}`, value: h.flatMap((x, j) => (x ? [`${VIERTEL[j]} ${x > 0 ? 'vor' : 'zurück'}`] : [])).join(', '), buttons: [b('5 Minuten vor', 'uhr', [i, 1]), b('5 Minuten zurück', 'uhr', [i, -1])] }))];
    if (d.ph === 1) { const z = f2bild(F2Z[df]), v = f2bild(d.o); return [P0, ...z.map((x, i) => ({ id: 'k' + i, label: `Kristall ${i + 1}`, value: `ist ${FARBE[v[i]]}, soll ${FARBE[x]}`, buttons: [] })), ...F2N.slice(0, F2R[df]).map((n, k) => ({ id: 'r' + k, label: 'Ring ' + n, buttons: [b('links herum', 'ring', [k, -1]), b('rechts herum', 'ring', [k, 1])] }))]; }
    if (d.ph === 2) return [P0, { id: 'q', label: `Ruf ${d.r + 1} von ${T3N[df]}`, value: t3ruf(df, d.r).map(x => x + 1).join(' – '), buttons: [] }, { id: 'e', label: 'Deine Antwort', value: d.e.map((x: number) => x + 1).join(' – ') || 'noch nichts', buttons: [...[0, 1, 2, 3, 4].map(x => b('Ton ' + (x + 1), 'ton', x)), b('Neu beginnen', 'neu')] }];
    if (d.ph === 3) { const s = k4schatten(K4[df]), v = k4schatten(d.k); const T = (a: boolean[]) => [2, 1, 0].map(y => a.slice(y * 3, y * 3 + 3).map(q => (q ? '■' : '·')).join('')).join(' / '); return [P0, { id: 's', label: 'Verlangte Schatten (vorn, von oben, Seite)', value: `${T(s.vorn)}   ${T(s.oben)}   ${T(s.seite)}`, buttons: [] }, { id: 'v', label: 'Deine Schatten', value: `${T(v.vorn)}   ${T(v.oben)}   ${T(v.seite)}`, buttons: [] }, ...[0, 1, 2].map(z => ({ id: 'z' + z, label: ['Vordere Ebene', 'Mittlere Ebene', 'Hintere Ebene'][z], value: d.k.filter((q: number) => Math.floor(q / 9) === z).length + ' Kristalle', buttons: Array.from({ length: 9 }, (_, i) => b(`${['unten', 'mittig', 'oben'][Math.floor(i / 3)]} ${['links', 'Mitte', 'rechts'][i % 3]}${d.k.includes(i + 9 * z) ? ' ●' : ''}`, 'kristall', i + 9 * z)) }))]; }
    return [P0, ...E5Q(df).map((t, i) => ({ id: 'f' + i, label: `Fassung ${i + 1}: ${t}`, value: d.f[i] < 0 ? 'leer' : 'Splitter ' + PHASEN[d.f[i]], buttons: [0, 1, 2, 3].map(k => b(PHASEN[k], 'splitter', [i, k])) })), { id: 'l', label: 'Signallampe', value: d.a.map((x: number) => (x === 1 ? '●' : '▬')).join(' ') || 'dunkel', buttons: [b('kurz', 'licht', 1), b('lang', 'licht', 2), b('von vorn', 'dunkel')] }];
  },
  status: d => `Phase ${d.ph + 1} von 5: ${PHASEN[d.ph]}`,
  hints: d => [`Der Kern prüft nacheinander, was du in den vier Vierteln gelernt hast. Zeit: Jede Uhr hat ihre eigene Minute, die Tafel nennt sie. Licht: Rot und Grün ergeben Gelb, alle drei ergeben Weiß. Klang: ${T3REGEL[d]} Raum: Drei Schatten gehören zu einem einzigen Körper.`, `Zeit: Stelle zuerst die Uhr ein, die nur von einem Hebel bewegt wird. Licht: Suche einen Kristall, in dem eine Farbe fehlt, und richte danach den Ring aus. Raum: Felder, die in einem Schatten leer sind, scheiden ganz aus. Erkenntnis: Der Kern stellt eine Frage. In der Empfangshalle hast du die Antwort gelernt: „Ich höre“${d < 2 ? '' : ' und „Ich komme“'}.`,
    `Zeit: Minuten ${Z1Z.slice(0, Z1U[d]).map((z, i) => `${VIERTEL[i]} ${z * 5}`).join(', ')}. Licht (Kristall 1 bis 6): ${f2bild(F2Z[d]).map(x => FARBE[x]).join(', ')}; Züge ab Anfang: ${f2loesung(d, [0, 0, 0]).map(([k, a]) => F2N[k] + (a > 0 ? ' rechts' : ' links')).join(', ')}. Klang: ${Array.from({ length: T3N[d] }, (_, r) => t3antwort(d, r).map(x => x + 1).join('-')).join(' | ')}. Raum: ${K4[d].map(q => `${['vorn', 'mitten', 'hinten'][Math.floor(q / 9)]} ${['unten', 'mittig', 'oben'][Math.floor(q / 3) % 3]} ${['links', 'Mitte', 'rechts'][q % 3]}`).join('; ')}. Splitter: ${E5L[d].map(k => PHASEN[k]).join(', ')}. Lampe: ${E5A[d].map(x => (x === 1 ? 'kurz' : 'lang')).join(', ')}.`],
  solve(df, s) { const d = structuredClone(s.puzzles.h8?.d ?? { ph: 0, ...anf(df, 0) }), o: Action[] = p8loes(df, d); for (let ph = d.ph + 1; ph < 5; ph++) { const q: any = {}; setze(q, df, ph); o.push(...p8loes(df, q)); } return o; },
  spec: { clues: 'Tafel mit den Minuten der Viertel, Farbvorgabe über den Kristallen, Notentafel des Kerns, drei Schattenbilder, Rätselsprüche an den Fassungen, Zeichenschlüssel aus Level 1.', solution: 'Fünf Phasen nacheinander; genaue Werte je Grad im dritten Tipp und in PUZZLE_SOLUTIONS.md.', why: 'Jede Phase hat genau eine Lösung; Eindeutigkeit ist durch Tests belegt.', alt: 'Klang ohne Hören lösbar, Raum über Liste oder Gerüst.', errors: 'Fehler setzen höchstens die laufende Eingabe zurück, nie eine fertige Phase.', access: 'Farben sind beschriftet, Töne nummeriert, Schatten auch als Text.', coop: 'Bis zu vier Personen übernehmen je ein Element.', save: 'Phase und Stand innerhalb der Phase.' },
};

// ------------------------------------------------------------------ Enden
export type Ende = 'A' | 'B' | 'C' | 'D'; export const D_GEHEIM = 12;
export const ENDEN: Record<Ende, { name: string; kurz: string }> = {
  A: { name: 'Die Wiedergeburt', kurz: 'Die Tore öffnen. Menschen dürfen zurückkehren und hier leben, mit der Grenze von hundert Teilen.' }, B: { name: 'Das geschützte Paradies', kurz: 'Die Stadt schlafen lassen. Das Meer behält, was es sich zurückgeholt hat.' },
  C: { name: 'Das Vermächtnis', kurz: 'Das Wissen mit hinaufnehmen. Die Stadt bleibt, wie sie ist, aber ihre Geschichte wird erzählt.' }, D: { name: 'Die vollkommene Harmonie', kurz: 'Keine dieser drei Antworten allein. Die Stadt, das Meer und die Menschen fragen einander künftig jedes Jahr aufs Neue.' } };
export const endeOffen = (s: GameState, e: Ende) => !!s.puzzles.h8?.solved && (e !== 'D' || s.secrets.length >= D_GEHEIM);
void perms; void S;

register({
  n: 5, key: 'level5', name: 'Das Herz von Abyssia', sub: 'Level 5', intro: intro5, outro: outro5, fragment: 'erkenntnis', goal: 'Den Kern erwecken und entscheiden, was aus Abyssia wird.', voice: ARCHIV5, music: 'herz', rooms: { h1: 'archiv', h3: 'archiv', archiv: 'archiv', h7: 'kabinett', kabinett: 'kabinett' },
  puzzles: [h1, h2, h3, h4, h5, h6, h7, h8], docs: docs5,
  items: [
    { id: 'schablone_a', level: 5, name: 'Halbe Schablone (oben)', text: 'Dünnes Messing mit quadratischen Löchern. Eine Kante ist gezahnt, als gehöre dort etwas hin.', model: 'schablone_a', scale: 6 }, { id: 'schablone_b', level: 5, name: 'Halbe Schablone (unten)', text: 'Dünnes Messing mit quadratischen Löchern und einer gezahnten Kante.', model: 'schablone_b', scale: 6 },
    { id: 'schablone', level: 5, name: 'Messingschablone', text: 'Ein Quadrat voller Löcher. Man könnte es auf etwas Geschriebenes legen.', model: 'schablone', scale: 6, detail: 'Am Rand steht sehr klein: „Erst drehen, dann lesen.“' },
    { id: 'hausschluessel', level: 5, name: 'Ein ganz normaler Hausschlüssel', text: 'Er passt nirgends in Abyssia. Auf dem Anhänger steht eine Adresse, die das Wasser verwischt hat.', model: 'hausschluessel', scale: 9, detail: 'Auf der Rückseite: „Falls ich es mir anders überlege. H.“' },
  ],
  combos: [{ x: 'schablone_a', y: 'schablone_b', out: 'schablone', text: 'Die Zähne greifen ineinander. Die Schablone ist vollständig.' }],
  secrets: [
    { id: 's5_leer', level: 5, name: 'Das leere Fach', where: 'Im Archiv: ein Fach im Walzenschrank, auf dem kein Name steht.', text: 'Im Fach liegt keine Walze, sondern ein Brief. Es ist der letzte der nicht abgeschickten.', doc: 'helene_geheim5' },
    { id: 's5_mantel', level: 5, name: 'Der Mantel am Haken', where: 'Im Kabinett der Gründerin: ein Wintermantel, den man unter Wasser nicht braucht.', text: 'In der Manteltasche steckt ein Hausschlüssel. Helene hat sich die Tür nach oben immer offen gehalten.', give: ['hausschluessel'] },
    { id: 's5_licht', level: 5, name: 'Die Antwort aus dem Graben', where: 'Auf der Aussichtsplattform: das alte Fernrohr, das nicht auf die Stadt gerichtet ist.', text: 'Weit draußen im Graben antwortet ein Licht. Es ist kein Mensch und keine Maschine. Es ist sehr groß, und es blinzelt.', doc: 'graben' },
  ],
  pickups: {},
  doors: [{ id: 'kabinett', name: 'Kabinett der Gründerin', open: s => done(s, 'h1') || done(s, 'h3'), why: 'An der Tür sitzt kein Schloss, nur eine Tafel: „Bitte erst zuhören.“ Vielleicht hilft das Archiv.' }],
  objective(s) {
    if (s.levelsDone.includes(5)) return 'Abyssia hat eine Antwort. Du kannst zum Kern zurückkehren und anders entscheiden.'; if (done(s, 'h8')) return 'Tritt an den Kern und entscheide, was aus der Stadt wird.';
    for (const [i, t] of [['h1', 'Ordne im Archiv die Stimmen der Stadt.'], ['h2', 'Bring die Erinnerungsstücke in ihre vier Kammern.'], ['h3', 'Ordne die mechanische Chronik im Archiv.'], ['h4', 'Knüpfe das Lichtnetz an der Kristalltafel.'], ['h5', 'Finde am Resonanzpult die Welle des Kerns.'], ['h6', 'Verteile auf der Plattform die Wärme im Modell der Stadt.'], ['h7', 'Lies im Kabinett das Vermächtnis der Gründerin.'], ['h8', 'Erwecke den Kern.']]) if (!done(s, i)) return t; return '';
  },
});
