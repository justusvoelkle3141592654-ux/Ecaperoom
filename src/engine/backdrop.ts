import { Scene, UniversalCamera, Vector3, Color4, DefaultRenderingPipeline, ImageProcessingConfiguration, type AbstractEngine } from '@babylonjs/core';
import { Ocean } from './ocean'; import { QUALITY, type Tier, DynRes } from './quality'; import { settings } from '../settings';
/** Meeresszene mit der Stadt für Hauptmenü und Einleitung. */
export class Backdrop {
  scene: Scene; cam: UniversalCamera; ocean: Ocean; t = 0; mode: 'menu' | 'intro' = 'menu'; it = 0; res: DynRes;
  constructor(engine: AbstractEngine, tier: Tier) { const q = QUALITY[tier]; this.res = new DynRes(engine, q, settings.autoRes); const s = (this.scene = new Scene(engine)); s.useRightHandedSystem = true; s.clearColor = new Color4(.004, .03, .045, 1); this.cam = new UniversalCamera('m', new Vector3(0, 20, 30), s); this.cam.inputs.clear(); this.cam.maxZ = 700; this.cam.fov = .95; this.ocean = new Ocean(s, q, () => settings.reduceMotion); this.ocean.cityWave = [0, 0, -110, 400]; this.ocean.fish([[-10, 22, -60, 26], [30, 14, -70, 18], [-40, 30, -100, 34], [10, 36, -120, 40]], [.8, 1.7]); this.ocean.motes(q.dust || 60, [50, 30, 50], [.6, .85, .9], .3, 24);
    if (q.post) { const ip = s.imageProcessingConfiguration; ip.toneMappingEnabled = true; ip.toneMappingType = ImageProcessingConfiguration.TONEMAPPING_ACES; ip.exposure = 1.5; ip.contrast = 1.1; const p = new DefaultRenderingPipeline('menue', true, s, [this.cam]); p.samples = q.msaa; p.fxaaEnabled = q.msaa < 4; p.bloomEnabled = true; p.bloomThreshold = .55; p.bloomWeight = .55; p.bloomKernel = 90; p.bloomScale = .5; p.imageProcessing.vignetteEnabled = true; p.imageProcessing.vignetteWeight = 2.2; p.imageProcessing.vignetteColor = new Color4(0, .01, .02, 0); } }
  async load() { await this.ocean.city(); this.scene.meshes.filter(m => /station_ext/.test(m.name)).forEach(m => m.setEnabled(true)); }
  update(dt: number) {
    this.t += dt; const slow = settings.reduceMotion ? 0 : 1;
    if (this.mode === 'menu') { const a = .55 + Math.sin(this.t * .02 * slow) * .5; this.cam.position.set(Math.sin(a) * 96, 25 + Math.sin(this.t * .05 * slow) * 3, -110 + Math.cos(a) * 96); const l = new Vector3(-30 * Math.cos(a), 15, -110 + 30 * Math.sin(a)); this.cam.setTarget(innerWidth < innerHeight ? new Vector3(0, 6, -110) : l); this.ocean.cityWave[3] = 400; }
    else { this.it += dt; const u = Math.min(1, this.it / 52), e = u * u * (3 - 2 * u); const P = (a: number, b: number) => a + (b - a) * e; this.cam.position.set(P(70, 6), P(96, 7.5), P(120, 34)); this.cam.setTarget(new Vector3(P(-40, 0), P(60, 7), P(-60, -20))); this.ocean.cityWave[3] = Math.max(0, (this.it - 14) * 9); }
    this.ocean.update(this.t);
  }
  intro() { this.mode = 'intro'; this.it = 0; }
  dispose() { this.ocean.dispose(); this.scene.dispose(); }
}
