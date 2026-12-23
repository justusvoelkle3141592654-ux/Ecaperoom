import type { Action, Ev, GameState, NewOpts } from '../shared/core';
import type { RoomInfo, ServerMsg, ClientMsg } from '../shared/net';
/** Verbindung zum Spielserver mit automatischem Wiedereinstieg. */
export class Net {
  ws?: WebSocket; me = ''; code = ''; token = ''; room: RoomInfo | null = null; closed = false; tries = 0; ping = 0; onRoom?: (r: RoomInfo) => void; onState?: (s: GameState, ev: Ev[], by: string, full: boolean) => void; onChat?: (n: string, t: string, id: string) => void; onPing?: (id: string, p: number[], k: string) => void; onPos?: (id: string, p: number[]) => void; onErr?: (t: string) => void; onLink?: (up: boolean) => void; onClock?: (elapsed: number, level: number) => void; onVote?: (what: string, n: number, of: number, mine: boolean) => void; private timer?: number;
  constructor(public name: string, public url = `${location.protocol === 'https:' ? 'wss' : 'ws'}://${location.host}/ws`) {}
  private open(first: ClientMsg) {
    const w = (this.ws = new WebSocket(this.url)); w.onopen = () => { this.tries = 0; w.send(JSON.stringify(first)); }; w.onmessage = e => this.recv(JSON.parse(e.data) as ServerMsg);
    w.onclose = () => { clearInterval(this.timer); if (this.closed) return; if (!this.token) { this.closed = true; this.onErr?.('Der Spielserver ist nicht erreichbar. Läuft er auf dem Gastgeber-PC, und seid ihr im selben WLAN?'); return; } this.onLink?.(false); if (++this.tries > 40) { this.closed = true; this.onErr?.('Die Verbindung ließ sich nicht wiederherstellen.'); return; } setTimeout(() => !this.closed && this.open({ k: 'join', code: this.code, name: this.name, token: this.token }), Math.min(5000, 500 * this.tries)); };
    clearInterval(this.timer); this.timer = window.setInterval(() => this.send({ k: 'hb', t: performance.now() }), 4000);
  }
  create(opts: NewOpts, save?: GameState) { this.open({ k: 'create', name: this.name, opts, save }); }
  join(code: string) { this.code = code; const old = sessionStorage.getItem('abyssia.room'); let token: string | undefined; try { const j = JSON.parse(old ?? '{}'); if (j.code === code) token = j.token; } catch { /* leer */ } this.open({ k: 'join', code, name: this.name, token }); }
  private recv(m: ServerMsg) {
    switch (m.k) {
      case 'you': this.me = m.id; this.token = m.token; this.code = m.code; sessionStorage.setItem('abyssia.room', JSON.stringify({ code: m.code, token: m.token })); this.onLink?.(true); break;
      case 'room': this.room = m.r; this.onRoom?.(m.r); break; case 'state': this.onState?.(m.s, m.ev, m.by, !!m.full); break; case 'pos': this.onPos?.(m.id, m.p); break; case 'chat': this.onChat?.(m.name, m.text, m.id); break; case 'ping': this.onPing?.(m.id, m.p, m.kind); break; case 'clock': this.onClock?.(m.e, m.l); break; case 'vote': this.onVote?.(m.what, m.n, m.of, m.mine); break; case 'hb': this.ping = performance.now() - m.t; break;
      case 'err': if (m.fatal) { this.closed = true; this.ws?.close(); } this.onErr?.(m.text); break;
    }
  }
  send(m: ClientMsg) { if (this.ws?.readyState === 1) this.ws.send(JSON.stringify(m)); }
  act(a: Action) { this.send({ k: 'act', a }); }
  leave() { this.closed = true; this.send({ k: 'leave' }); clearInterval(this.timer); sessionStorage.removeItem('abyssia.room'); this.ws?.close(); }
}
