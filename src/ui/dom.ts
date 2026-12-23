type Kid = Node | string | number | null | undefined | false | Kid[];
/** Kleiner DOM-Helfer: h('button.wichtig', { onclick }, 'Text') */
export function h<K extends string>(sel: K, props: Record<string, any> | null = null, ...kids: Kid[]): any {
  const [tag, ...cls] = sel.split('.'); const e = document.createElement(tag || 'div'); if (cls.length) e.className = cls.join(' ');
  for (const [k, v] of Object.entries(props ?? {})) { if (v === undefined || v === null || v === false) continue; if (k.startsWith('on')) (e as any)[k] = v; else if (k === 'style' && typeof v === 'object') Object.assign(e.style, v); else if (k in e && typeof v !== 'string' && !k.startsWith('aria')) (e as any)[k] = v; else e.setAttribute(k, v === true ? '' : String(v)); }
  add(e, kids); return e;
}
export function add(e: Node, kids: Kid[]) { for (const k of kids) { if (Array.isArray(k)) add(e, k); else if (k !== null && k !== undefined && k !== false) e.appendChild(typeof k === 'object' ? (k as Node) : document.createTextNode(String(k))); } }
export const $ = (id: string) => document.getElementById(id)!;
/** Hält den Tastaturfokus in einem Dialog. */
export function trap(e: HTMLElement) { const f = () => [...e.querySelectorAll<HTMLElement>('button:not([disabled]),input,select,textarea,[tabindex="0"]')].filter(x => x.offsetParent); e.addEventListener('keydown', ev => { if (ev.key !== 'Tab') return; const l = f(); if (!l.length) return; const a = l[0], b = l[l.length - 1]; if (ev.shiftKey && document.activeElement === a) { b.focus(); ev.preventDefault(); } else if (!ev.shiftKey && document.activeElement === b) { a.focus(); ev.preventDefault(); } }); queueMicrotask(() => { (e.querySelector<HTMLElement>('[autofocus]') ?? e).focus({ preventScroll: true }); }); }
const I: Record<string, string> = {
  inv: 'M4 8h16v11H4zM8 8V6a4 4 0 0 1 8 0v2M4 13h16', journal: 'M5 4h12a2 2 0 0 1 2 2v14H7a2 2 0 0 1-2-2zM5 18a2 2 0 0 1 2-2h12M9 8h6', hint: 'M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9V16h7v-2.1A6 6 0 0 0 12 3z', menu: 'M4 7h16M4 12h16M4 17h16', map: 'M4 6l5-2 6 2 5-2v14l-5 2-6-2-5 2zM9 4v14M15 6v14', lamp: 'M9 3h6l-1 6v11h-4V9zM9 6h6', eye: 'M2 12s4-6 10-6 10 6 10 6-4 6-10 6S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z', back: 'M10 5l-7 7 7 7M3 12h18', list: 'M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01', chat: 'M4 5h16v11H9l-5 4z', ping: 'M12 21s7-6.4 7-11a7 7 0 0 0-14 0c0 4.600 7 11 7 11zM12 8a2 2 0 1 0 0 4 2 2 0 0 0 0-4z', play: 'M7 4l13 8-13 8z', stop: 'M6 6h12v12H6z', close: 'M5 5l14 14M19 5L5 19',
};
export const icon = (n: string) => { const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('aria-hidden', 'true'); s.classList.add('ic'); const p = document.createElementNS(s.namespaceURI!, 'path'); p.setAttribute('d', I[n]); s.appendChild(p); return s; };
export const mmss = (t: number) => { const s = Math.max(0, Math.floor(t)); const hh = Math.floor(s / 3600); return (hh ? hh + ':' : '') + String(Math.floor(s / 60) % 60).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); };
