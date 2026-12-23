import { settings } from '../settings';
/** Tastatur, Maus und Touch in einer einheitlichen Schnittstelle. */
class Input {
  keys = new Set<string>(); stick = { x: 0, y: 0 }; run = false; enabled = false; touch = matchMedia('(pointer: coarse)').matches; onLook?: (dx: number, dy: number) => void; onTap?: (x: number, y: number) => void; onHold?: (down: boolean, x: number, y: number) => void; onZoom?: (d: number) => void; onKey?: (a: string) => void; onMove?: (x: number, y: number) => void; mouse = { x: 0, y: 0 }; /** Gesetzt, sobald das Gedrückthalten selbst etwas ausgelöst hat; dann zählt das Loslassen nicht mehr als Klick. */ heldFired = false; locked = false; wantLock = () => true;
  private pts = new Map<number, { x: number; y: number; sx: number; sy: number; t: number; stick: boolean }>(); private pinch = 0;
  move() { let x = this.stick.x, y = this.stick.y; const k = settings.keys, d = (c: string, alt: string) => (this.keys.has(k[c]) || this.keys.has(alt) ? 1 : 0); x += d('right', 'ArrowRight') - d('left', 'ArrowLeft'); y += d('fwd', 'ArrowUp') - d('back', 'ArrowDown'); const l = Math.hypot(x, y); this.run = this.keys.has(k.run) || l > 1.5 && this.stick.y > .95; return l > 1 ? { x: x / l, y: y / l } : { x, y }; }
  attach(c: HTMLCanvasElement, stickEl: HTMLElement) {
    addEventListener('keydown', e => { const t = e.target as HTMLElement; if (/INPUT|TEXTAREA|SELECT/.test(t.tagName)) return; if (!e.repeat) { this.keys.add(e.code); const a = Object.entries(settings.keys).find(k => k[1] === e.code)?.[0]; if (a) this.onKey?.(a); if (e.code === 'Escape') this.onKey?.('esc'); } if (this.enabled && /^Arrow|^Space|^Tab/.test(e.code) && t === document.body) e.preventDefault(); });
    addEventListener('keyup', e => this.keys.delete(e.code)); addEventListener('blur', () => { this.keys.clear(); this.stick.x = this.stick.y = 0; });
    document.addEventListener('pointerlockchange', () => { this.locked = document.pointerLockElement === c; });
    c.addEventListener('contextmenu', e => e.preventDefault());
    c.addEventListener('pointerdown', e => {
      this.touch = e.pointerType === 'touch'; this.mouse = { x: e.clientX, y: e.clientY }; if (!this.enabled) return;
      if (e.pointerType === 'mouse') { if (!this.locked && this.wantLock()) { try { const p: any = c.requestPointerLock(); p?.catch?.(() => 0); } catch { /* ohne Zeigersperre weiter */ } } }
      try { c.setPointerCapture(e.pointerId); } catch { /* egal */ } this.pts.set(e.pointerId, { x: e.clientX, y: e.clientY, sx: e.clientX, sy: e.clientY, t: e.timeStamp, stick: false }); this.heldFired = false; this.onHold?.(true, e.clientX, e.clientY); if (this.pts.size === 2) this.pinch = this.dist();
    });
    c.addEventListener('pointermove', e => {
      this.mouse = { x: e.clientX, y: e.clientY }; this.onMove?.(e.clientX, e.clientY); if (!this.enabled) return; if (this.locked) { if (Math.abs(e.movementX) < 300) this.onLook?.(e.movementX * .0021, e.movementY * .0021); return; }
      const p = this.pts.get(e.pointerId); if (!p) return; const dx = e.clientX - p.x, dy = e.clientY - p.y; p.x = e.clientX; p.y = e.clientY; if (this.pts.size === 2) { const d = this.dist(); this.onZoom?.((d - this.pinch) * .006); this.pinch = d; return; } if (Math.hypot(p.x - p.sx, p.y - p.sy) > 4) this.onLook?.(dx * .0052 * (this.touch ? settings.touchSens : 1), dy * .0052 * (this.touch ? settings.touchSens : 1));
    });
    const up = (e: PointerEvent) => { const p = this.pts.get(e.pointerId); this.pts.delete(e.pointerId); this.onHold?.(false, e.clientX, e.clientY); if (p && this.enabled && !this.heldFired && e.timeStamp - p.t < (e.pointerType === 'mouse' ? 4000 : 700) && Math.hypot(p.x - p.sx, p.y - p.sy) < 12) this.onTap?.(this.locked ? innerWidth / 2 : e.clientX, this.locked ? innerHeight / 2 : e.clientY); };
    c.addEventListener('pointerup', up); c.addEventListener('pointercancel', e => this.pts.delete(e.pointerId)); c.addEventListener('wheel', e => { if (this.enabled) this.onZoom?.(-e.deltaY * .001); }, { passive: true });
    let id = -1; const knob = stickEl.firstElementChild as HTMLElement; const mv = (e: PointerEvent) => { const r = stickEl.getBoundingClientRect(), R = r.width / 2; let x = (e.clientX - r.left - R) / R, y = (e.clientY - r.top - R) / R; const l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l; } this.stick.x = Math.abs(x) < .12 ? 0 : x; this.stick.y = Math.abs(y) < .12 ? 0 : -y; knob.style.transform = `translate(${x * R * .6}px,${y * R * .6}px)`; };
    stickEl.addEventListener('pointerdown', e => { id = e.pointerId; stickEl.setPointerCapture(id); mv(e); }); stickEl.addEventListener('pointermove', e => { if (e.pointerId === id) mv(e); }); const end = () => { id = -1; this.stick.x = this.stick.y = 0; knob.style.transform = ''; }; stickEl.addEventListener('pointerup', end); stickEl.addEventListener('pointercancel', end);
  }
  private dist() { const [a, b] = [...this.pts.values()]; return Math.hypot(a.x - b.x, a.y - b.y); }
  unlock() { if (this.locked) document.exitPointerLock(); }
}
export const input = new Input();
