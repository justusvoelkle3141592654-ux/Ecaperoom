import { register, mod, type PuzzleDef, type Diff } from './core';
import { act, rep, isDone as done, intIn } from './kit';
import { docs3, intro3, outro3, ARCHIV3, CHOICE3 } from './content3';
// ------------------------------------------------------------------ K1 Die beschädigte Musikdose
export const K1A = [1, 3, 2, 4], K1B: number[][] = [[4, 2, 3, 1], [4, 2, 3, 1], [3, 1, 2, 0], [3, 1, 2, 1], [3, 1, 2, 1]];
export const k1sol = (d: Diff) => [...K1A, ...K1B[d]];
export const k1start = (d: Diff) => { const s = k1sol(d); return s.map((v, i) => (d === 4 && i === 1 ? 0 : i < 4 || (d === 0 && i < 6) ? v : -1)); };
const k1: PuzzleDef = {
  id: 'k1', level: 3, name: 'Die beschädigte Musikdose', place: 'Foyer, Tisch neben dem Eingang', view: 'k1', coins: 10, needs: [],
  goal: 'Setze die fehlenden Stifte auf die Walze.', learn: 'Ein Muster erkennen und fortsetzen: Eine Melodie ist auch ein Bild.',
  init: d => ({ t: k1start(d) }),
  op(d, op, a, c, df) {
    if (op === 'stift' && Array.isArray(a) && intIn(a[0], 0, 7) && intIn(a[1], 0, 4)) { if (df < 4 && k1start(df)[a[0]] >= 0) { c.say('Dieser Stift sitzt fest. Er ist noch gut.'); c.sfx('deny'); return; } d.t[a[0]] = d.t[a[0]] === a[1] ? -1 : a[1]; c.sfx('click'); }
    if (op === 'spiel') { const w = k1sol(df), k = w.filter((v, i) => v === d.t[i]).length; c.ev.push({ e: 'melodie', x: [...d.t] }); if (k === 8) return true; c.say(d.t.includes(-1) ? 'Die Walze dreht sich. An den leeren Stellen klickt es nur.' : df <= 2 ? `Die Melodie stolpert. ${k} von 8 Stiften sitzen richtig.` : 'Die Melodie stolpert. Irgendwo stimmt ein Stift noch nicht.'); }
  },
  onSolve(c) { c.doc('ton_clara1'); c.say('Die kleine Tänzerin dreht sich, und die Melodie läuft ohne ein einziges Stocken durch.'); },
  controls: (d, df) => [...d.t.map((v: number, i: number) => ({ id: 's' + i, label: `Spalte ${i + 1}`, value: v < 0 ? 'kein Stift' : `Stift auf Zunge ${v + 1}`, buttons: df < 4 && k1start(df)[i] >= 0 ? [] : [0, 1, 2, 3, 4].map(k => ({ label: String(k + 1), op: 'stift', a: [i, k] })) })), { id: 'go', label: 'Kurbel', buttons: [{ label: 'Walze drehen', op: 'spiel' }] }],
  hints: d => ['Im Deckel der Dose klebt ein Zettel von Anton Brehm. Er beschreibt, wie die zweite Hälfte aus der ersten entsteht.', ['Lies die erste Hälfte von rechts nach links.', 'Lies die erste Hälfte von rechts nach links.', 'Lies die erste Hälfte von rechts nach links und setze jeden Stift eine Zunge tiefer.', 'Rückwärts und eine Zunge tiefer. Nur der letzte Stift ist wieder der allererste.', 'Erst den verbogenen zweiten Stift zurechtrücken: zwei Zungen höher als der erste. Dann rückwärts und eine Zunge tiefer, der letzte Stift gleicht dem ersten.'][d], 'Von links nach rechts: ' + k1sol(d).map(v => v + 1).join(', ') + '.'],
  solve: d => [...k1sol(d).flatMap((v, i) => (v !== k1start(d)[i] ? [act('k1', 'stift', [i, v])] : [])), act('k1', 'spiel')],
  spec: { clues: 'Zettel von Anton Brehm im Deckel; die unversehrte erste Hälfte der Walze.', solution: 'Zungen von links: 2 4 3 5, dann rückwärts 5 3 4 2 (bis Anfänger), eine Zunge tiefer 4 2 3 1 (Normal), letzter Stift wie der erste 4 2 3 2 (Experte, Meister). Meister: Stift 2 ist verbogen und gehört auf Zunge 4.', why: 'Die Melodie geht denselben Weg zurück; das Muster ist auf der Walze sichtbar.', alt: 'Bis „Normal“ hilft die Zahl richtiger Stifte.', errors: 'Falsche Stifte lassen sich beliebig oft versetzen.', access: 'Vollständig als Bild lösbar; jeder Ton leuchtet auf der Walze auf und trägt eine Nummer.', coop: 'Eine Person liest, die andere setzt.', save: 'Lage aller Stifte.' },
};
// ------------------------------------------------------------------ K2 Das Echo der Logen
export const LOGE_S = [3, 6, 1, 8, 5.5, 2.5, 7.5, 4.5]; export const LOGE_ZU = [[1, 3, 4, 6], [3, 4, 6], [3, 4], [1, 6], [4]];
export const k2sek = (d: Diff, i: number) => LOGE_S[i] + (d >= 3 && i > 3 ? 2 : 0);
export const k2sol = (d: Diff) => [0, 1, 2, 3, 4, 5, 6, 7].filter(i => !LOGE_ZU[d].includes(i)).sort((a, b) => k2sek(d, a) - k2sek(d, b));
const k2: PuzzleDef = {
  id: 'k2', level: 3, name: 'Das Echo der Logen', place: 'Dirigentenpult vor der Bühne', view: 'k2', coins: 10, needs: [],
  goal: 'Entzünde die Lampen der Logen in der Reihenfolge ihres Echos.', learn: 'Schall braucht Zeit; aus Zeiten wird eine Reihenfolge.',
  init: () => ({ f: [] as number[] }),
  op(d, op, a, c, df) {
    const w = k2sol(df); if (op === 'leer') { d.f = []; c.sfx('click'); } if (op === 'ruf') { c.ev.push({ e: 'echo', x: df <= 1 ? w : [w[0]] }); c.say(df <= 1 ? 'Dein Schlag auf die Glocke läuft durch den Saal. Eine Loge nach der anderen blitzt auf.' : 'Dein Schlag läuft durch den Saal. Nur die erste Loge blitzt hell auf, die übrigen sind zu schwach.'); }
    if (op === 'loge' && intIn(a, 0, 7)) { if (LOGE_ZU[df].includes(a)) { c.say(`Vor Loge ${a + 1} ist der Vorhang zugezogen. Samt schluckt jedes Echo.`); c.sfx('deny'); return; } if (d.f.includes(a)) return; d.f.push(a); c.ev.push({ e: 'loge', n: a }); if (w[d.f.length - 1] !== a) { d.f = []; c.sfx('deny'); c.say(`Loge ${a + 1} war noch nicht an der Reihe. Die Lampen verlöschen.`); return; } if (d.f.length === w.length) return true; }
  },
  onSolve(c) { c.doc('foto_konzert'); c.say('Rund um den Saal brennen die Lampen der Logen. Der Raum hört wieder zu.'); c.sfx('chime'); },
  controls: (d, df) => [{ id: 'r', label: 'Glocke am Pult', value: 'Entzündet: ' + (d.f.map((i: number) => i + 1).join(', ') || 'keine'), buttons: [{ label: 'Anschlagen', op: 'ruf' }, { label: 'Von vorn', op: 'leer' }] }, ...LOGE_S.map((_, i) => ({ id: 'l' + i, label: `Loge ${i + 1}, ${i < 4 ? 'unterer' : 'oberer'} Rang`, value: LOGE_ZU[df].includes(i) ? 'Vorhang geschlossen' : d.f.includes(i) ? 'Lampe brennt' : 'Vorhang offen, dunkel', buttons: [{ label: 'Lampe entzünden', op: 'loge', a: i, off: d.f.includes(i) }] }))],
  hints: d => ['Auf dem Pult liegt Claras Echoheft mit den Zeiten der Logen. Sieh dir außerdem an, welche Vorhänge offen sind.', 'Je kürzer die Zeit, desto früher kommt das Echo. Geschlossene Vorhänge schlucken den Schall, diese Logen fallen weg.' + (d >= 3 ? ' Beachte den Nachtrag zum oberen Rang.' : ''), 'Reihenfolge: Loge ' + k2sol(d).map(i => i + 1).join(', ') + '.'],
  solve: d => k2sol(d).map(i => act('k2', 'loge', i)),
  spec: { clues: 'Echoheft auf dem Pult mit Sekunden je Loge; offene und geschlossene Vorhänge im Saal.', solution: 'Entdecker 3 6 1 8; Anfänger 3 6 1 8 2; Normal 3 6 1 8 2 7; Experte 3 1 6 8 5 4; Meister 3 1 6 2 8 4 7.', why: 'Das Echo der nächsten Loge kommt zuerst. Samt schluckt Schall. Ab Experte kommen im oberen Rang zwei Sekunden dazu.', alt: 'Bis „Anfänger“ zeigt die Glocke die ganze Folge als Lichter.', errors: 'Bei falscher Reihenfolge verlöschen die Lampen, man beginnt neu.', access: 'Echo erscheint als Lichtblitz; Zeiten stehen als Zahlen im Heft.', coop: 'Eine Person liest vom Pult aus, die andere ruft offene Vorhänge.', save: 'Bisher entzündete Logen.' },
};
// ------------------------------------------------------------------ K3 Die singenden Gläser
export const K3V = [2, 4, 1, 5, 3, 0], K3N = [3, 4, 5, 5, 6]; const dick = (d: Diff, i: number) => (d >= 3 && i === 2 ? 1 : d === 4 && i === 4 ? -1 : 0);
/** Zahl der Linien im Sand bei Füllhöhe v. */
export const k3linien = (d: Diff, i: number, v: number) => 6 - v + dick(d, i); export const k3karte = (d: Diff, i: number) => k3linien(d, i, K3V[i]);
const k3: PuzzleDef = {
  id: 'k3', level: 3, name: 'Die singenden Gläser', place: 'Gläsertisch im linken Seitengang', view: 'k3', coins: 20, needs: ['k1'],
  goal: 'Fülle jedes Glas so, dass der Sand das Muster der Karte zeigt.', learn: 'Zwischen Füllhöhe, Ton und Muster besteht ein fester Zusammenhang.',
  init: d => ({ v: Array(K3N[d]).fill(3), z: [] as number[] }),
  op(d, op, a, c, df) {
    if (op === 'voll' && Array.isArray(a) && intIn(a[0], 0, d.v.length - 1) && (a[1] === 1 || a[1] === -1)) { const n = d.v[a[0]] + a[1]; if (n < 0 || n > 5) { c.say(n < 0 ? 'Das Glas ist schon leer.' : 'Noch ein Schluck, und es läuft über.'); return; } d.v[a[0]] = n; c.sfx('valve'); }
    if (op === 'streich') { d.z = d.v.map((v: number, i: number) => k3linien(df, i, v)); c.ev.push({ e: 'glas', x: [...d.v] }); const k = d.v.filter((v: number, i: number) => v === K3V[i]).length; if (k === d.v.length) return true; c.say(df <= 2 ? `Der Sand tanzt und kommt zur Ruhe. ${k} von ${d.v.length} Mustern stimmen mit der Karte überein.` : 'Der Sand tanzt und kommt zur Ruhe. Noch gleichen nicht alle Muster den Karten.'); }
  },
  onSolve(c) { c.s.flags.garderobe = true; c.doc('klangtafel'); c.say('Alle Gläser singen zugleich. Irgendwo hinter der Bühne springt ein Schloss auf.'); c.sfx('unlock'); },
  controls: (d, df) => [...d.v.map((v: number, i: number) => ({ id: 'g' + i, label: `Glas ${i + 1}${dick(df, i) > 0 ? ' (dickwandig)' : dick(df, i) < 0 ? ' (hauchdünn)' : ''}, Karte: ${k3karte(df, i)} Linien`, value: `${v} von 5 Schluck${d.z.length ? `, Sand zeigt ${d.z[i]} Linien` : ''}`, buttons: [{ label: 'Weniger', op: 'voll', a: [i, -1] }, { label: 'Mehr', op: 'voll', a: [i, 1] }] })), { id: 'go', label: 'Bogen', buttons: [{ label: 'Gläser anstreichen', op: 'streich' }] }],
  hints: d => ['Streiche die Gläser einmal an und vergleiche: Welche Füllung zeigt wie viele Linien? Das Merkblatt daneben hilft.', 'Mehr Wasser bedeutet einen tieferen Ton und weniger Linien. Ein leeres Glas zeigt sechs, jeder Schluck nimmt eine weg.' + (d >= 3 ? ' Das dickwandige Glas zeigt immer eine Linie mehr' + (d === 4 ? ', das hauchdünne eine weniger.' : '.') : ''), 'Füllung in Schluck: ' + K3V.slice(0, K3N[d]).join(', ') + '.'],
  solve: d => [...K3V.slice(0, K3N[d]).flatMap((v, i) => rep(Math.abs(v - 3), act('k3', 'voll', [i, Math.sign(v - 3)]))), act('k3', 'streich')],
  spec: { clues: 'Karten mit Klangfiguren vor jedem Glas, Merkblatt, eigener Versuch mit dem Sand.', solution: 'Füllung 2, 4, 1, 5, 3, 0 (je Grad die ersten 3 bis 6 Gläser).', why: 'Linien = 6 minus Füllung; dickes Glas eine mehr, dünnes eine weniger.', alt: 'Durch Vergleichen von Sandmuster und Karte lösbar, ohne das Merkblatt zu lesen.', errors: 'Falsche Füllungen haben keine Folge.', access: 'Klang als Sandmuster sichtbar, Linienzahl als Ziffer in der Liste.', coop: 'Jede Person füllt ein Glas.', save: 'Füllung aller Gläser und letztes Muster.' },
};
// ------------------------------------------------------------------ K4 Das unsichtbare Orchester
export const INSTR = ['Geige', 'Cello', 'Flöte', 'Horn', 'Harfe', 'Pauke']; /** Platz → Instrument; 0–2 vorn, 3–5 hinten, je von links */ export const k4sol = [0, 4, 1, 2, 3, 5]; export const K4START = [5, 2, 0, 4, 1, 3];
type Reg = { t: string; ok: (p: number[]) => boolean }; const reihe = (x: number) => Math.floor(x / 3), sp = (x: number) => x % 3;
export const K4R: Reg[][] = [
  [{ t: 'Die Geige sitzt vorn links.', ok: p => p[0] === 0 }, { t: 'Rechts neben der Geige sitzt die Harfe.', ok: p => p[4] === p[0] + 1 }, { t: 'Das Cello sitzt vorn rechts.', ok: p => p[1] === 2 }, { t: 'Die Flöte sitzt hinten links.', ok: p => p[2] === 3 }, { t: 'Das Horn sitzt hinten in der Mitte.', ok: p => p[3] === 4 }],
  [{ t: 'Die Geige sitzt vorn links.', ok: p => p[0] === 0 }, { t: 'Rechts neben der Geige sitzt die Harfe.', ok: p => p[4] === p[0] + 1 }, { t: 'Das Cello sitzt in derselben Reihe wie die Harfe.', ok: p => reihe(p[1]) === reihe(p[4]) }, { t: 'Die Flöte sitzt genau hinter der Geige.', ok: p => p[2] === p[0] + 3 }, { t: 'Die Pauke steht hinten rechts.', ok: p => p[5] === 5 }],
  [{ t: 'Vorn sitzen nur Instrumente mit Saiten.', ok: p => [0, 1, 4].every(i => p[i] < 3) }, { t: 'Die Harfe hat links und rechts einen Nachbarn.', ok: p => sp(p[4]) === 1 }, { t: 'Das Horn sitzt genau hinter der Harfe.', ok: p => p[3] === p[4] + 3 }, { t: 'Die Pauke steht ganz rechts.', ok: p => sp(p[5]) === 2 }, { t: 'Die Flöte sitzt genau hinter der Geige.', ok: p => p[2] === p[0] + 3 }],
  [{ t: 'Die Harfe hat links und rechts einen Nachbarn.', ok: p => sp(p[4]) === 1 }, { t: 'Das Horn sitzt genau hinter der Harfe.', ok: p => p[3] === p[4] + 3 }, { t: 'Geige und Flöte sitzen hintereinander, die Geige vorn.', ok: p => p[2] === p[0] + 3 }, { t: 'Die Pauke steht hinten, aber nicht auf der linken Seite.', ok: p => reihe(p[5]) === 1 && sp(p[5]) > 0 }],
  [{ t: 'Das Horn sitzt genau hinter der Harfe.', ok: p => p[3] === p[4] + 3 }, { t: 'Geige und Flöte sitzen hintereinander, die Geige vorn.', ok: p => p[2] === p[0] + 3 }, { t: 'Das Cello und die Geige sitzen in derselben Reihe, aber nicht nebeneinander.', ok: p => reihe(p[1]) === reihe(p[0]) && Math.abs(p[1] - p[0]) > 1 }, { t: 'Die Flöte sitzt weiter links als die Pauke.', ok: p => sp(p[2]) < sp(p[5]) }],
];
const k4: PuzzleDef = {
  id: 'k4', level: 3, name: 'Das unsichtbare Orchester', place: 'Auf der Bühne', view: 'k4', coins: 30, needs: ['k2'],
  goal: 'Setze jedes Instrument auf den richtigen Platz.', learn: 'Aus mehreren unvollständigen Aussagen einen Plan erschließen.',
  init: () => ({ p: [...K4START], w: -1 }),
  op(d, op, a, c, df) {
    if (op === 'platz' && intIn(a, 0, 5)) { if (d.w < 0) { d.w = a; c.sfx('grab'); } else { if (d.w !== a) { [d.p[d.w], d.p[a]] = [d.p[a], d.p[d.w]]; c.sfx('take'); } d.w = -1; } }
    if (op === 'probe') { d.w = -1; const k = d.p.filter((x: number, i: number) => x === k4sol[i]).length; c.ev.push({ e: 'probe', x: d.p.map((x: number, i: number) => (df <= 2 ? x === k4sol[i] : k === 6)) }); if (k === 6) return true; c.say(df <= 1 ? `${k} von 6 Instrumenten sitzen richtig. Sie leuchten kurz auf.` : df === 2 ? 'Wer richtig sitzt, leuchtet kurz auf. Die anderen räuspern sich.' : 'Es klingt wie ein Orchester, das durcheinandersitzt.'); c.sfx('deny'); }
  },
  onSolve(c) { c.doc('sitzplan'); c.say('Ohne einen einzigen Musiker beginnt das Orchester zu stimmen. Goldene Umrisse sitzen auf den Stühlen.'); },
  controls: d => [...d.p.map((x: number, i: number) => ({ id: 'p' + i, label: `${i < 3 ? 'Vorn' : 'Hinten'} ${['links', 'Mitte', 'rechts'][i % 3]}`, value: INSTR[x] + (d.w === i ? ' (aufgenommen)' : ''), buttons: [{ label: d.w < 0 ? 'Aufnehmen' : d.w === i ? 'Zurückstellen' : 'Hier tauschen', op: 'platz', a: i }] })), { id: 'go', label: 'Klingel des Konzertmeisters', buttons: [{ label: 'Stimmen lassen', op: 'probe' }] }],
  hints: d => ['Die Notiz des Konzertmeisters liegt auf dem Notenständer am Bühnenrand. Links und rechts sind vom Saal aus gemeint.', 'Beginne mit der Aussage, die nur an einer Stelle möglich ist: Harfe und Horn stehen in derselben Spalte, Geige und Flöte ebenso.', 'Vorn von links: Geige, Harfe, Cello. Hinten von links: Flöte, Horn, Pauke.'],
  solve: () => { const p = [...K4START], r = []; for (let i = 0; i < 6; i++) if (p[i] !== k4sol[i]) { const j = p.indexOf(k4sol[i]); r.push(act('k4', 'platz', i), act('k4', 'platz', j)); [p[i], p[j]] = [p[j], p[i]]; } return [...r, act('k4', 'probe')]; },
  spec: { clues: 'Notiz des Konzertmeisters auf dem Notenständer.', solution: 'Vorn: Geige, Harfe, Cello. Hinten: Flöte, Horn, Pauke (jeweils von links, vom Saal aus).', why: 'Die Aussagen lassen in jedem Grad genau eine Sitzordnung zu; der Test zählt alle 720 durch.', alt: 'Keine zweite Ordnung ist möglich.', errors: 'Bis „Normal“ leuchten richtig besetzte Plätze auf.', access: 'Instrumente sind benannt und als Umriss zu sehen, der Klang ist nur Beigabe.', coop: 'Eine Person liest im Saal, die andere tauscht auf der Bühne.', save: 'Sitzordnung und aufgenommenes Instrument.' },
};
// ------------------------------------------------------------------ K5 Die verlorenen Noten
export const K5N = [4, 5, 6, 6, 7]; const KET = [0, 6, 3, 1, 4, 1, 6, 3], MIT = [[5, 2], [0, 3], [6, 1], [2, 4], [6, 3], [0, 4], [1, 5]];
export interface Streifen { n: number[]; ende: boolean; anfang: boolean }
export const k5streifen = (d: Diff): Streifen[] => Array.from({ length: K5N[d] }, (_, i) => ({ n: [KET[i], ...MIT[i], KET[i + 1]], anfang: i === 0, ende: i === K5N[d] - 1 }));
export const dreh = (n: number[]) => [...n].reverse().map(v => 6 - v);
export const K5O: number[][] = [[2, 0, 3, 1], [3, 1, 4, 0, 2], [4, 2, 0, 5, 1, 3], [4, 2, 0, 5, 1, 3], [5, 2, 4, 0, 6, 1, 3]]; const K5F = [[], [], [], [2, 4], [1, 3, 5]]; export const K5FEHLT = [1, 2, 3];
export const k5ok = (d: Diff, o: number[], f: boolean[]) => { const S = k5streifen(d); const l = o.map(i => (f[i] ? dreh(S[i].n) : S[i].n)); return S[o[0]].anfang && !f[o[0]] && S[o.at(-1)!].ende && !f[o.at(-1)!] && l.every((n, i) => !i || l[i - 1][3] === n[0]); };
const k5: PuzzleDef = {
  id: 'k5', level: 3, name: 'Die verlorenen Noten', place: 'Notenwand im rechten Seitengang', view: 'k5', coins: 20, needs: ['k2'], needItems: ['blatt1', 'blatt2', 'blatt3'],
  goal: 'Füge die Notenstreifen zu einer durchgehenden Linie zusammen.', learn: 'Anschlüsse vergleichen, ohne Noten lesen zu müssen.',
  init: d => ({ o: [...K5O[d]], f: Array.from({ length: K5N[d] }, (_, i) => K5F[d].includes(i)), ein: false }),
  op(d, op, a, c, df) {
    if (op === 'blatt') { if (d.ein) return; const b = ['blatt1', 'blatt2', 'blatt3']; const n = b.filter(x => c.has(x)).length; if (n < 3) { c.say(`Drei Streifen fehlen an der Wand. ${n ? `Du hast ${n} davon.` : 'Sie müssen im Saal verstreut liegen.'}`); c.sfx('deny'); return; } b.forEach(x => c.drop(x)); d.ein = true; c.sfx('page'); c.say('Alle Streifen hängen wieder an der Wand, nur nicht in der richtigen Reihenfolge.'); }
    if (!d.ein) return; const n = d.o.length;
    if (op === 'schieb' && Array.isArray(a) && intIn(a[0], 0, n - 1) && (a[1] === 1 || a[1] === -1)) { const j = a[0] + a[1]; if (j < 0 || j >= n) return; [d.o[a[0]], d.o[j]] = [d.o[j], d.o[a[0]]]; c.sfx('page'); }
    if (op === 'dreh' && intIn(a, 0, n - 1)) { if (df < 3) { c.say('Alle Streifen hängen richtig herum.'); return; } d.f[d.o[a]] = !d.f[d.o[a]]; c.sfx('page'); }
    if (op === 'schieb' || op === 'dreh') return k5ok(df, d.o, d.f);
  },
  onSolve(c) { c.doc('partitur'); c.say('Die Linie läuft ohne Bruch von der ersten bis zur letzten Note. Über der Wand leuchtet ein Titel auf: „Die hundertjährige Symphonie“.'); c.sfx('chime'); },
  onReset(d, c) { if (d.ein) for (const b of ['blatt1', 'blatt2', 'blatt3']) { const k = c.s.archive.indexOf(b); if (k >= 0) c.s.archive.splice(k, 1); if (!c.s.inv.includes(b)) c.s.inv.push(b); } },
  controls: (d, df) => { const Sx = k5streifen(df); return [...(!d.ein ? [{ id: 'b', label: 'Leere Klammern', value: 'Drei Streifen fehlen', buttons: [{ label: 'Gefundene Streifen aufhängen', op: 'blatt' }] }] : []), ...d.o.map((s: number, i: number) => { const n = d.f[s] ? dreh(Sx[s].n) : Sx[s].n, weg = !d.ein && K5FEHLT.includes(s); return { id: 'o' + i, label: `Platz ${i + 1}`, value: weg ? 'leer' : `Höhen ${n.join(' ')}${Sx[s].anfang ? ', mit Schlüssel' : ''}${Sx[s].ende ? ', mit Schlussstrich' : ''}${d.f[s] ? ', Kopf unten' : ''}`, buttons: d.ein ? [{ label: 'Nach links', op: 'schieb', a: [i, -1], off: !i }, { label: 'Nach rechts', op: 'schieb', a: [i, 1], off: i === d.o.length - 1 }, ...(df >= 3 ? [{ label: 'Auf den Kopf drehen', op: 'dreh', a: i }] : [])] : [] }; })]; },
  hints: d => ['Drei Streifen fehlen: einer liegt auf einem Sitz im Parkett, einer unter dem Flügel, einer am Gläsertisch. Danach geht es nur um die Linie, nicht um die Töne.', 'Vorn hängt der Streifen mit dem Notenschlüssel. Jeder nächste beginnt auf genau der Höhe, auf der der vorige aufhört.' + (d >= 3 ? ' Manche hängen verkehrt herum: Das Zeichen für den Notenkopf in der Ecke muss oben links stehen.' : ''), 'Höhe am Anfang jedes Streifens der Reihe nach: ' + KET.slice(0, K5N[d]).join(', ') + ' (0 ist die unterste Linie).'],
  solve: (d, s) => { const q = s.puzzles.k5?.d ?? { o: K5O[d], f: Array.from({ length: K5N[d] }, (_, i) => K5F[d].includes(i)), ein: false }; const r: any[] = q.ein ? [] : [{ t: 'take', id: 'blatt1' }, { t: 'take', id: 'blatt2' }, { t: 'take', id: 'blatt3' }, act('k5', 'blatt')]; const o = [...q.o]; o.forEach((x, i) => q.f[x] && r.push(act('k5', 'dreh', i))); for (let i = 0; i < o.length; i++) for (let j = o.indexOf(i); j > i; j--) { r.push(act('k5', 'schieb', [j, -1])); [o[j], o[j - 1]] = [o[j - 1], o[j]]; } return r; },
  spec: { clues: 'Notenschlüssel auf dem ersten, Schlussstrich auf dem letzten Streifen; Höhe der Linie an den Rändern.', solution: 'Anfangshöhen in der Folge 0, 6, 3, 1, 4, 1, 6 (je Grad die ersten 4 bis 7). Ab Experte müssen einige Streifen gedreht werden.', why: 'Nur eine Reihenfolge nutzt alle Streifen und bricht nirgends ab; der Test zählt alle Anordnungen durch.', alt: 'Keine zweite Ordnung ergibt eine durchgehende Linie.', errors: 'Die Prüfung läuft von selbst; es gibt keinen Fehlversuch.', access: 'Höhen stehen als Zahlen in der Liste; Notenkenntnis ist nicht nötig.', coop: 'Mehrere suchen Streifen, eine Person ordnet.', save: 'Reihenfolge, Drehung, aufgehängte Streifen.' },
};
// ------------------------------------------------------------------ K6 Das mechanische Metronom
export const K6S = [[12, 6], [12, 6, 4], [12, 8, 6], [12, 9, 6], [12, 9, 7, 8]]; export const PENDEL = ['Großes Pendel', 'Mittleres Pendel', 'Kleines Pendel', 'Viertes Pendel'];
const k6: PuzzleDef = {
  id: 'k6', level: 3, name: 'Das mechanische Metronom', place: 'Künstlergarderobe', view: 'k6', coins: 30, needs: ['k3'],
  goal: 'Stelle die Pendel so ein, dass sie im richtigen Verhältnis schwingen.', learn: 'Verhältnisse in Längen übersetzen.',
  init: d => ({ r: K6S[d].map((_, i) => (i ? 10 : 12)) }),
  op(d, op, a, c, df) {
    if (op === 'raste' && Array.isArray(a) && intIn(a[0], 0, d.r.length - 1) && (a[1] === 1 || a[1] === -1)) { if (!a[0]) { c.say('Das große Pendel ist auf Raste 12 festgeschraubt. Alles andere richtet sich nach ihm.'); return; } d.r[a[0]] = Math.min(12, Math.max(1, d.r[a[0]] + a[1])); c.sfx('tick'); }
    if (op === 'los') { const w = K6S[df], k = w.filter((v, i) => i && v === d.r[i]).length; c.ev.push({ e: 'pendel', x: [...d.r] }); if (k === w.length - 1) return true; c.say(df <= 2 ? `Die Pendel laufen auseinander. ${k} von ${w.length - 1} stimmen.` : 'Die Pendel laufen auseinander.'); }
  },
  onSolve(c) { c.doc('taktkarte'); c.say('Die Pendel trennen sich, kreuzen sich und kommen im selben Augenblick wieder zusammen. Eine Karte fällt aus dem Gehäuse.'); c.sfx('clockwork'); },
  controls: d => [...d.r.map((v: number, i: number) => ({ id: 'p' + i, label: PENDEL[i], value: `Raste ${v}`, buttons: i ? [{ label: 'Höher (schneller)', op: 'raste', a: [i, -1] }, { label: 'Tiefer (langsamer)', op: 'raste', a: [i, 1] }] : [] })), { id: 'go', label: 'Auslöser', buttons: [{ label: 'Pendel loslassen', op: 'los' }] }],
  hints: d => ['Claras Zettel am Spiegel sagt, wie oft jedes Pendel in derselben Zeit schwingt. Die Rasten geben die Dauer eines Schwungs an.', 'Raste 12 heißt: Ein Schwung dauert zwölf Zeiteinheiten. Wer in derselben Zeit doppelt so oft schwingt, braucht pro Schwung nur die Hälfte.' + (d === 4 ? ' Beachte, dass das kleine Pendel eine Raste zu viel anzeigt.' : ''), 'Rasten: ' + K6S[d].map((v, i) => `${PENDEL[i]} ${v}`).join(', ') + '.'],
  solve: d => [...K6S[d].flatMap((v, i) => (i ? rep(Math.abs(v - 10), act('k6', 'raste', [i, Math.sign(v - 10)])) : [])), act('k6', 'los')],
  spec: { clues: 'Zettel am Spiegel der Garderobe, Zahlen an den Rasten, sichtbares Schwingen der Pendel.', solution: 'Rasten: Entdecker 12/6; Anfänger 12/6/4; Normal 12/8/6; Experte 12/9/6; Meister 12/9/7/8 (das kleine zeigt eine Raste zu viel an).', why: 'Dauer mal Anzahl der Schwünge ist für alle Pendel gleich.', alt: 'Durch Beobachten lösbar: Die Pendel müssen gleichzeitig wieder zusammentreffen.', errors: 'Bis „Normal“ nennt das Spiel die Zahl richtiger Pendel.', access: 'Rasten als Zahl; die Bewegung ist langsam und lässt sich mit „Weniger Bewegung“ abschalten.', coop: 'Jede Person stellt ein Pendel.', save: 'Raste jedes Pendels.' },
};
// ------------------------------------------------------------------ K7 Die Wasserorgel
export const REG: { n: string; v: number[] }[] = [{ n: 'Brandung', v: [1, 1, 0, 0, 0] }, { n: 'Dünung', v: [0, 1, 1, 1, 0] }, { n: 'Tiefe', v: [0, 0, 0, 1, 1] }, { n: 'Gischt', v: [1, 0, 1, 0, 1] }];
export const K7C = [[1, 2, 2, 0], [0, 1, 3, 0], [1, 2, 2, 1], [3, 2, 2, 4], [4, 2, 2, 4]]; export const k7hoehe = (n: number[]) => [0, 1, 2, 3, 4].map(p => mod(REG.reduce((s, r, i) => s + r.v[p] * (n[i] ?? 0), 0), 5));
export const k7ziel = (d: Diff) => k7hoehe(K7C[d]);
const k7: PuzzleDef = {
  id: 'k7', level: 3, name: 'Die Wasserorgel', place: 'Orgel an der Rückwand der Bühne', view: 'k7', coins: 30, needs: ['k4'],
  goal: 'Bringe das Wasser in den fünf Pfeifen auf die Höhe der gemalten Welle.', learn: 'Mehrere Größen, die sich gegenseitig verändern, geschickt zusammenführen.',
  init: () => ({ n: [0, 0, 0, 0] }),
  op(d, op, a, c, df) {
    if (op === 'leer') { d.n = [0, 0, 0, 0]; c.sfx('steam'); c.ev.push({ e: 'orgel', x: k7hoehe(d.n) }); }
    if (op === 'zug' && intIn(a, 0, 3)) { const h0 = k7hoehe(d.n); d.n[a] = (d.n[a] + 1) % 5; const h = k7hoehe(d.n); c.ev.push({ e: 'orgel', x: h, n: a }); if (h.every((v, i) => v === k7ziel(df)[i])) return true; if (h.some((v, i) => v < h0[i])) c.say('Eine Pfeife läuft über und beginnt wieder ganz unten.'); }
  },
  onSolve(c) { c.doc('ton_wal'); c.say('Das Wasser steht in der Form einer Welle, und die Orgel atmet ein. Ein Ton, den man eher spürt als hört.'); },
  controls: (d, df) => [{ id: 'h', label: 'Wasser in den Pfeifen', value: k7hoehe(d.n).join(' · ') + '   Ziel ' + k7ziel(df).join(' · '), buttons: [{ label: 'Alles ablassen', op: 'leer' }] }, ...REG.map((r, i) => ({ id: 'r' + i, label: `Register „${r.n}“`, value: df <= 2 ? 'hebt Pfeife ' + r.v.flatMap((v, p) => (v ? [p + 1] : [])).join(', ') : `gezogen: ${d.n[i]}`, buttons: [{ label: 'Ziehen', op: 'zug', a: i }] }))],
  hints: d => ['Hinter den Pfeifen ist eine Welle gemalt, sie gibt die Höhen vor. Ziehe jedes Register einmal und beobachte, welche Pfeifen steigen.', 'Nur „Brandung“ und „Gischt“ bewegen die erste Pfeife, nur „Tiefe“ und „Gischt“ die letzte. Über vier Stufen beginnt eine Pfeife von vorn, fünfmal Ziehen ändert also nichts.', 'Vom leeren Zustand aus: ' + REG.map((r, i) => `${r.n} ${K7C[d][i]}-mal`).join(', ') + '.'],
  solve: (d, s) => { const n = s.puzzles.k7?.d.n ?? [0, 0, 0, 0]; return K7C[d].flatMap((v, i) => rep(mod(v - n[i], 5), act('k7', 'zug', i))); },
  spec: { clues: 'Gemalte Welle hinter den Pfeifen, sichtbares Steigen des Wassers, bis „Normal“ Beschriftung der Register.', solution: 'Brandung/Dünung/Tiefe/Gischt: 1-2-2-0, 0-1-3-0, 1-2-2-1, 3-2-2-4, 4-2-2-4 Züge.', why: 'Jedes Register hebt feste Pfeifen um eine Stufe; nach der vierten beginnt eine Pfeife wieder unten.', alt: 'Die Reihenfolge der Züge spielt keine Rolle.', errors: 'Ablassen stellt den Anfang wieder her.', access: 'Höhen als Zahlen; der Klang ist Beigabe.', coop: 'Zu zweit: Eine Person zieht, die andere beobachtet die Pfeifen. Allein genauso lösbar.', save: 'Zahl der Züge je Register.' },
};
// ------------------------------------------------------------------ K8 Die hundertjährige Symphonie
export const RINGE = ['Stimme', 'Loge', 'Takt', 'Muster', 'Pfeife'], RN = [6, 8, 12, 7, 5], K8N = [2, 3, 4, 5, 5]; /** Flöte, Loge 3, Raste 6, vier Linien, Pfeife 4 */ export const k8sol = [2, 2, 5, 4, 3];
export const ringWert = (r: number, v: number) => (r === 0 ? INSTR[v] : r === 1 ? `Loge ${v + 1}` : r === 2 ? `Raste ${v + 1}` : r === 3 ? `${v} Linien` : `Pfeife ${v + 1}`);
const k8: PuzzleDef = {
  id: 'k8', level: 3, name: 'Die hundertjährige Symphonie', place: 'Dirigentenkonsole in der Mitte der Bühne', view: 'k8', coins: 50, needs: ['k1', 'k2', 'k3', 'k4', 'k5', 'k6', 'k7'], needItems: ['stab'],
  goal: 'Stelle die Partitur ein und dirigiere die zweite Hälfte der Symphonie.', learn: 'Alles zusammenführen, was der Saal gezeigt hat.',
  init: d => ({ r: Array(K8N[d]).fill(0), stab: false }),
  op(d, op, a, c, df) {
    if (op === 'stab') { if (d.stab) return; if (!c.has('stab')) { c.say(c.has('stabgriff') || c.has('stabspitze') ? 'Ein halber Taktstock dirigiert nichts. Griff und Spitze gehören zusammen.' : 'Die Schale auf der Konsole ist leer. Ein Taktstock fehlt.'); c.sfx('deny'); return; } c.drop('stab'); d.stab = true; c.sfx('click'); c.say('Der Taktstock liegt in der Schale. Rund um die Bühne wird es still.'); }
    if (op === 'ring' && Array.isArray(a) && intIn(a[0], 0, d.r.length - 1) && (a[1] === 1 || a[1] === -1)) { d.r[a[0]] = mod(d.r[a[0]] + a[1], RN[a[0]]); c.sfx('dial'); }
    if (op === 'einsatz') { if (!d.stab) { c.say('Ohne Taktstock kein Einsatz.'); c.sfx('deny'); return; } const k = d.r.filter((v: number, i: number) => v === k8sol[i]).length; if (k === d.r.length) return true; c.sfx('deny'); c.say(df <= 2 ? `Ein Einsatz, ein Zögern. ${k} von ${d.r.length} Ringen stimmen.` : 'Ein Einsatz, ein Zögern, dann Stille.'); }
  },
  onSolve(c) { c.s.flags.konzert = true; c.ev.push({ e: 'transform' }); },
  onReset(d, c) { if (d.stab) { const k = c.s.archive.indexOf('stab'); if (k >= 0) c.s.archive.splice(k, 1); c.s.inv.push('stab'); } },
  controls: d => [{ id: 's', label: 'Schale auf der Konsole', value: d.stab ? 'Taktstock liegt bereit' : 'leer', buttons: [{ label: 'Taktstock einlegen', op: 'stab', off: d.stab }] }, ...d.r.map((v: number, i: number) => ({ id: 'r' + i, label: `Ring „${RINGE[i]}“`, value: ringWert(i, v), buttons: [{ label: 'Zurück', op: 'ring', a: [i, -1] }, { label: 'Weiter', op: 'ring', a: [i, 1] }] })), { id: 'go', label: 'Einsatz', buttons: [{ label: 'Dirigieren', op: 'einsatz' }] }],
  hints: d => ['Den Taktstock gibt es in zwei Teilen: Der Griff liegt in der Garderobe, die Spitze steckt im Pult. Die Partitur im Tagebuch beschreibt jeden Ring.', 'Sitzplan, Echoheft, Taktkarte, Klangtafel und die Welle der Orgel beantworten je eine Zeile der Partitur.', k8sol.slice(0, K8N[d]).map((v, i) => `${RINGE[i]}: ${ringWert(i, v)}`).join(', ') + '. Dann dirigieren.'],
  solve: (d, s) => { const r = s.puzzles.k8?.d.r ?? Array(K8N[d]).fill(0); const kurz = (i: number) => { const k = mod(k8sol[i] - r[i], RN[i]); return k > RN[i] / 2 ? k - RN[i] : k; }; return [{ t: 'take', id: 'stabgriff' }, { t: 'take', id: 'stabspitze' }, { t: 'combine', x: 'stabgriff', y: 'stabspitze' }, act('k8', 'stab'), ...r.flatMap((_: any, i: number) => rep(Math.abs(kurz(i)), act('k8', 'ring', [i, Math.sign(kurz(i))]))), act('k8', 'einsatz')]; },
  spec: { clues: 'Partitur (aus „Die verlorenen Noten“), Sitzplan, Echoheft, Taktkarte, Klangtafel, Welle hinter der Orgel.', solution: 'Stimme Flöte, Loge 3, Takt Raste 6, Muster vier Linien, Pfeife 4 (je Grad die ersten 2 bis 5 Ringe).', why: 'Jede Zeile der Partitur verweist auf genau ein gelöstes Rätsel und hat dort nur eine Antwort.', alt: 'Bis „Normal“ hilft die Zahl richtiger Ringe.', errors: 'Ein falscher Einsatz hat keine Folge.', access: 'Alle Ringe tragen Wörter oder Zahlen; kein Gehör nötig.', coop: 'Jede Person stellt einen Ring.', save: 'Ringe und Taktstock.' },
};
register({
  n: 3, key: 'level3', name: 'Das Konzert der Tiefsee', sub: 'Level 3', intro: intro3, outro: outro3, fragment: 'klang', goal: 'Die zweite Hälfte der hundertjährigen Symphonie aufführen.', voice: ARCHIV3, choice: CHOICE3, music: 'konzert', rooms: { garderobe: 'garderobe', nah_schrank: 'garderobe', k6: 'garderobe', nah_schmink: 'garderobe' },
  puzzles: [k1, k2, k3, k4, k5, k6, k7, k8], docs: docs3,
  items: [
    ...[1, 2, 3].map(i => ({ id: 'blatt' + i, level: 3, name: `Notenstreifen ${['I', 'II', 'III'][i - 1]}`, text: ['Ein Streifen Notenpapier mit vier Köpfen und einer goldenen Linie.', 'Noch ein Streifen. Jemand hat „nicht knicken!“ an den Rand geschrieben. Er ist geknickt.', 'Ein Streifen mit einem Teefleck in Form eines Wals.'][i - 1], model: 'notenblatt', scale: 5 })),
    { id: 'stabgriff', level: 3, name: 'Griff eines Taktstocks', text: 'Birnenform, Elfenbeinfarbe, abgegriffen von vielen Abenden.', model: 'stabgriff', scale: 10 }, { id: 'stabspitze', level: 3, name: 'Weiße Holzspitze', text: 'Dünn, gerade und erstaunlich leicht. Am Ende sitzt ein Gewinde.', model: 'stabspitze', scale: 5 },
    { id: 'stab', level: 3, name: 'Taktstock', text: 'Griff und Spitze, wieder ein Ganzes.', model: 'stab', scale: 4.6, detail: 'In den Griff ist geritzt: „Erst hören, dann heben. C. V.“' },
    { id: 'taenzerin', level: 3, name: 'Kleine Tänzerin', text: 'Eine Figur aus Porzellan, nicht größer als ein Daumen. Sie steht auf einem Bein und lächelt.', model: 'taenzerin', scale: 9, detail: 'Unter dem Fuß: „Ersatz. Die erste ist mit Clara nach oben gegangen.“' },
  ],
  combos: [{ x: 'stabgriff', y: 'stabspitze', out: 'stab', text: 'Das Gewinde greift. Ein vollständiger Taktstock.' }],
  secrets: [
    { id: 's3_platz', level: 3, name: 'Der Platz neben der Säule', where: 'Letzte Reihe links, neben der Säule: ein Sitz mit einem kleinen Kissen.', text: 'Unter dem Kissen steckt ein Brief. Hier hat jemand oft geschlafen, und niemand hat es ihm übel genommen.', doc: 'edgar_platz' },
    { id: 's3_souffleur', level: 3, name: 'Der Kasten der Souffleuse', where: 'Am vorderen Bühnenrand: eine halbrunde Haube aus Messing.', text: 'Die Haube klappt auf. Innen klebt ein Brief, der nie abgeschickt wurde.', doc: 'helene_geheim3' },
    { id: 's3_spiegel', level: 3, name: 'Die zweite Tänzerin', where: 'In der Garderobe: die Hutschachtel auf dem Schrank.', text: 'Unter Seidenpapier liegt eine kleine Tänzerin aus Porzellan.', give: ['taenzerin'] },
  ],
  pickups: { blatt1: { item: 'blatt1' }, blatt2: { item: 'blatt2' }, blatt3: { item: 'blatt3' }, stabgriff: { item: 'stabgriff' }, stabspitze: { item: 'stabspitze' } },
  doors: [{ id: 'garderobe', name: 'Künstlergarderobe', open: s => !!s.flags.garderobe, why: 'Das Schloss hat kein Schlüsselloch, nur eine kleine Membran. Es wartet auf einen Klang.' }],
  objective(s) {
    if (s.levelsDone.includes(3)) return 'Das Konzert ist zu Ende. Der Saal klingt nach.'; if (done(s, 'k8')) return 'Tritt auf die gehobene Bühne und geh durch das Tor hinter der Orgel.';
    for (const [i, t] of [['k1', 'Repariere die Musikdose im Foyer.'], ['k2', 'Wecke vom Dirigentenpult aus das Echo der Logen.'], ['k3', 'Bringe die Gläser im linken Seitengang zum Singen.'], ['k5', 'Suche drei Notenstreifen und ordne die Notenwand.'], ['k4', 'Gib dem unsichtbaren Orchester seine Plätze.'], ['k6', 'Stelle das Metronom in der Garderobe.'], ['k7', 'Fülle die Wasserorgel zur Welle.'], ['k8', 'Dirigiere die zweite Hälfte der Symphonie.']]) if (!done(s, i)) return t; return '';
  },
});

