/** Fassung als einzelne Webseite ohne eigenen Server: kein Mehrspieler, kein Service Worker, Downloads über die Plattform. */
export const ARTEFAKT = import.meta.env.MODE === 'artefakt';
/** Schreibt in den Browserspeicher; ist er gesperrt, läuft das Spiel ohne ihn weiter. */
export function merke(k: string, v: string) { try { localStorage.setItem(k, v); } catch { /* Speicher gesperrt */ } }
/** Bietet eine Datei zum Speichern an. Liefert einen Fehlertext oder leer. */
export async function sichere(name: string, text: string): Promise<string> {
  if (!ARTEFAKT) { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type: 'application/json' })); a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000); return ''; }
  const d = await (window as any).claude?.use?.('downloads'); if (!d) return 'Diese Ansicht erlaubt keine Downloads. Der Spielstand bleibt in diesem Browser gespeichert.';
  try { await d.save({ filename: name, data: text }); return ''; } catch { return 'Die Datei wurde nicht gespeichert.'; }
}
