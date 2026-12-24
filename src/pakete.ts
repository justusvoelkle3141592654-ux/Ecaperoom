import { ARTEFAKT } from './umgebung';
/** Fassung ohne Server: Oberflächen liegen unter kurzen Namen in t/, Stimmen und Geräusche zusammengefügt in wenigen MP3-Dateien. index.json ordnet zu. */
interface Index { b: Record<string, string>; t: Record<string, [string, number, number]> }
let idx: Promise<Index> | undefined, bilder: Record<string, string> = {}; const pak = new Map<string, Promise<Blob>>();
const index = () => (idx ??= fetch('assets/ton/index.json').then(r => r.json()));
function paket(n: string) { let p = pak.get(n); if (!p) { p = fetch(`assets/ton/${n}.mp3`).then(r => (r.ok ? r.blob() : Promise.reject(new Error(`Tondatei ${n} fehlt`)))); p.catch(() => pak.delete(n)); pak.set(n, p); } return p; }
/** Liest eine Tondatei, gleich ob einzeln oder zusammengefügt. */
export async function datei(u: string): Promise<ArrayBuffer> { if (ARTEFAKT) { const e = (await index()).t[u]; if (e) return (await paket(e[0])).slice(e[1], e[1] + e[2]).arrayBuffer(); } const r = await fetch(u); if (!r.ok || /html/.test(r.headers.get('content-type') ?? '')) throw new Error(u); return r.arrayBuffer(); }
/** Lädt die Zuordnung, bevor Oberflächen angefordert werden. */
export async function vorbereiten() { if (ARTEFAKT) bilder = (await index()).b; }
export const bildUrl = (u: string) => bilder[u] ?? u;
