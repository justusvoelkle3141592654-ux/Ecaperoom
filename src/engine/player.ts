import { UniversalCamera, Vector3, PhysicsCharacterController, CharacterSupportedState, type Scene, Scalar, Quaternion } from '@babylonjs/core';
import { settings } from '../settings';
import { input } from './input';
export type Mode = 'free' | 'guided' | 'comfort';
export interface View { id: string; title: string; eye: number[]; look: number[]; floor?: number }
/** Ich-Perspektive mit Havok-Figur, geführte Blickpunkte und Komfortmodus. */
export class Player {
  cam: UniversalCamera; ctl?: PhysicsCharacterController; yaw = 0; pitch = 0; vel = Vector3.Zero(); frozen = false; step = 0; onStep?: () => void; private bob = 0; feet = new Vector3(); private tween?: { t: number; d: number; p0: Vector3; p1: Vector3; y0: number; y1: number; a0: number; a1: number; done?: () => void }; closeup: View | null = null; private back?: { p: Vector3; y: number; a: number }; atView = 'start'; eyeH = 1.66;
  constructor(private scene: Scene) { this.cam = new UniversalCamera('cam', new Vector3(0, 1.66, 13), scene); this.cam.minZ = .04; this.cam.maxZ = 600; this.cam.fov = 1.05; this.cam.inputs.clear(); this.cam.rotationQuaternion = undefined as any; }
  spawn(x: number, z: number, yaw: number, y = 0) {
    this.feet.set(x, y, z); this.yaw = yaw; this.pitch = 0; this.vel.setAll(0); if (this.ctl) this.ctl.setPosition(new Vector3(x, y + .88, z)); else this.ctl = new PhysicsCharacterController(new Vector3(x, y + .88, z), { capsuleHeight: 1.7, capsuleRadius: .3 }, this.scene);
    this.ctl.maxSlopeCosine = Math.cos(.8); this.ctl.maxCharacterSpeedForSolver = 8; this.ctl.keepDistance = .04; this.ctl.characterMass = 45; this.ctl.characterStrength = 900; this.place();
  }
  private dir(look: number[], eye: Vector3) { const d = new Vector3(look[0], look[1], look[2]).subtract(eye); return { y: Math.atan2(d.x, -d.z), a: Math.atan2(d.y, Math.hypot(d.x, d.z)) }; }
  private fly(p: Vector3, y: number, a: number, done?: () => void) { const c = this.cam.position; let dy = y - this.yaw; dy = Math.atan2(Math.sin(dy), Math.cos(dy)); const d = settings.moveMode === 'comfort' || settings.reduceMotion ? .001 : Math.min(1.4, .5 + Vector3.Distance(c, p) * .11); this.tween = { t: 0, d, p0: c.clone(), p1: p, y0: this.yaw, y1: this.yaw + dy, a0: this.pitch, a1: a, done }; }
  focus(v: View) { if (!this.closeup) this.back = { p: this.cam.position.clone(), y: this.yaw, a: this.pitch }; this.closeup = v; const e = new Vector3(...(v.eye as [number, number, number])); const asp = this.scene.getEngine().getAspectRatio(this.cam), l = new Vector3(...(v.look as [number, number, number])); if (asp < 1.25) e.addInPlace(e.subtract(l).scale(Math.min(1, (1.25 / asp - 1) * .75))); const d = this.dir(v.look, e); this.fly(e, d.y, d.a); }
  unfocus() { if (!this.closeup) return; this.closeup = null; const b = this.back!; this.fly(b.p, b.y, b.a); }
  goto(v: View) { this.atView = v.id; const e = new Vector3(...(v.eye as [number, number, number])), d = this.dir(v.look, e); const fy = v.floor ?? 0; e.y = fy + this.eyeH; this.fly(e, d.y, d.a, () => { this.feet.set(e.x, fy, e.z); this.ctl!.setPosition(new Vector3(e.x, fy + .9, e.z)); }); }
  get busy() { return !!this.tween; }
  look(dx: number, dy: number) { if (this.tween || this.frozen) return; const k = (this.closeup ? .35 : 1) * settings.sens; this.yaw += dx * k; this.pitch = Scalar.Clamp(this.pitch - dy * k * (settings.invertY ? -1 : 1), -1.45, 1.45); }
  update(dt: number) {
    if (this.tween) { const w = this.tween; w.t += dt; const u = Math.min(1, w.t / w.d), e = u * u * (3 - 2 * u); this.cam.position = Vector3.Lerp(w.p0, w.p1, e); this.yaw = Scalar.Lerp(w.y0, w.y1, e); this.pitch = Scalar.Lerp(w.a0, w.a1, e); if (u >= 1) { this.tween = undefined; w.done?.(); } this.rot(); return; }
    if (this.closeup) { this.rot(); return; }
    const c = this.ctl!; const f = settings.moveMode === 'guided' || this.frozen ? { x: 0, y: 0 } : input.move(); const run = input.run ? 1.65 : 1, sp = 2.5 * run * (settings.moveMode === 'comfort' ? .75 : 1);
    const s = Math.sin(this.yaw), k = Math.cos(this.yaw); const want = new Vector3((f.x * k + f.y * s) * sp, 0, (f.x * s - f.y * k) * sp);
    const down = new Vector3(0, -1, 0), sup = c.checkSupport(dt, down), on = sup.supportedState === CharacterSupportedState.SUPPORTED; const cur = c.getVelocity(); const a = 1 - Math.exp(-dt * (on ? 12 : 2)); const v = new Vector3(Scalar.Lerp(cur.x, want.x, a), on ? Math.max(-.5, sup.averageSurfaceVelocity.y) : cur.y - 9.81 * dt, Scalar.Lerp(cur.z, want.z, a)); if (on) { v.x += sup.averageSurfaceVelocity.x * a; v.z += sup.averageSurfaceVelocity.z * a; }
    c.setVelocity(v); c.integrate(dt, sup, new Vector3(0, -9.81, 0)); const p = c.getPosition(); if (p.y < -30) { this.spawn(0, 12, 0); return; }
    const h = Math.hypot(v.x, v.z); this.step += h * dt; if (on && h > .5 && this.step > 1.45) { this.step = 0; this.onStep?.(); } this.bob = Scalar.Lerp(this.bob, on ? h : 0, Math.min(1, dt * 6)); const ny = p.y - .88; this.feet.x = p.x; this.feet.z = p.z; this.feet.y = Math.abs(ny - this.feet.y) > .6 ? ny : Scalar.Lerp(this.feet.y, ny, Math.min(1, dt * 14)); this.place();
  }
  private place() { const b = settings.headBob && !settings.reduceMotion && settings.moveMode === 'free' ? Math.sin(this.step / 1.45 * Math.PI * 2) * .016 * Math.min(1, this.bob / 2.5) : 0; this.cam.position.set(this.feet.x, this.feet.y + this.eyeH + b, this.feet.z); this.rot(); }
  /** setTarget verschiebt die Kamera um 1 mm, wenn Ziel und Kamera dasselbe z haben. Ohne Zurücksetzen wandert der Blick quer zum Raum jedes Bild weiter. */
  private rot() { const c = this.cam, z = c.position.z; c.setTarget(c.position.add(this.forward().scale(100))); c.position.z = z; }
  forward() { const c = Math.cos(this.pitch); return new Vector3(Math.sin(this.yaw) * c, Math.sin(this.pitch), -Math.cos(this.yaw) * c); }
}
void Quaternion;
