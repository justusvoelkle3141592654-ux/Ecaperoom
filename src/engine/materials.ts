import { Color3, PBRMaterial, Texture, type Scene, type BaseTexture, Constants } from '@babylonjs/core';
import { bildUrl, vorbereiten } from '../pakete';
import F from './farben.json';
import { BakedLight, type BakeKind } from './light';
interface Def { t?: string; c?: [number, number, number]; m?: number; r?: number; n?: number; s?: number; keepMetal?: boolean; tex?: boolean; sheen?: [number, number, number]; e?: [number, number, number]; a?: number; coat?: number; two?: boolean }
const D: Record<string, Def> = {
  marble: { t: 'marble_01', c: [1.02, .98, .9], r: .32, s: 1, coat: .3 }, granite: { t: 'granite_tile_03', c: [.45, .45, .46], r: .32, coat: .25 }, mahogany: { t: 'rosewood_veneer1', c: [.5, .36, .3], r: .55, coat: .35 }, darkwood: { t: 'lacquered_cherry_wood', c: [.75, .62, .55], r: .55, coat: .25 },
  plaster: { t: 'white_plaster_02', c: [1.25, 1.17, .98], r: 1 }, plaster_teal: { t: 'white_plaster_02', c: [.34, .62, .6], r: 1 },
  brass: { t: 'blue_metal_plate', tex: false, c: [.86, .60, .26], m: 1, r: .42, n: .5 }, brass_dark: { t: 'blue_metal_plate', tex: false, c: [.50, .33, .14], m: 1, r: .85, n: .7 }, copper: { t: 'blue_metal_plate', tex: false, c: [.80, .42, .26], m: 1, r: .5, n: .6 },
  steel: { t: 'blue_metal_plate', tex: false, c: [.52, .54, .55], m: 1, r: .8, n: .7 }, iron: { t: 'metal_plate_02', tex: false, c: [.13, .13, .14], m: 1, r: .8, n: .6 },
  green_paint: { t: 'green_metal_rust', keepMetal: true, c: [.8, .9, .85], r: .9 }, blue_paint: { t: 'blue_metal_plate', c: [.55, .8, .9], r: .9 }, red_paint: { t: 'blue_metal_plate', tex: false, c: [.42, .035, .025], r: .8, coat: .4 },
  leather: { t: 'brown_leather', c: [1.1, .85, .7], r: .8 }, velvet: { t: 'velour_velvet', c: [.75, .3, .35], r: 1, sheen: [.35, .06, .08] }, velvet_teal: { t: 'velour_velvet', tex: false, c: [.02, .17, .19], r: 1, sheen: [.08, .3, .32] },
  woodfloor: { t: 'old_wooden_floor_02', r: .55 }, tiles: { t: 'interior_tiles', r: .38 }, stonefloor: { t: 'large_floor_tiles_02', r: .5 }, checker: { t: 'floor_tiles_06', c: [1.1, 1.05, 1], r: .35 }, whitetiles: { t: 'long_white_tiles', r: .4 }, stone: { t: 'seaworn_stone_tiles', r: .75 }, rust: { t: 'rust_coarse_01', keepMetal: true },
  porcelain: { c: [.82, .79, .7], r: .25, coat: .5 }, black: { c: [.015, .015, .018], r: .45 }, paper: { c: [.74, .66, .48], r: .95 }, canvas_paper: { c: [.8, .72, .53], r: .95 }, rubber: { c: [.025, .025, .025], r: .85 },
  soil: { c: [.06, .04, .03], r: 1 }, leaf: { c: [.06, .2, .05], r: .6, two: true }, crystal: { c: [.25, .85, .9], r: .06, e: [.05, .35, .4] }, bulb: { c: [1, .85, .62], r: .5, e: [1, .66, .34] }, lamp_teal: { c: [.4, .9, .95], r: .4, e: [.25, .8, .95] },
  glass: { c: [.75, .9, .9], r: .05, a: .16 }, glass_sea: { c: [.3, .6, .7], r: .04, a: .07 }, water: { c: [.03, .16, .18], r: .03, a: .75 },
  leaf2: { c: [.13, .32, .06], r: .55, two: true }, leaf3: { c: [.03, .14, .07], r: .5, two: true }, bark: { t: 'palm_tree_bark', r: 1 }, moss: { t: 'leafy_grass', r: 1 }, rock: { t: 'mossy_rock', r: 1 },
  slate: { t: 'slate_floor_02', r: .42, coat: .15 }, parkett: { t: 'herringbone_parquet', r: .42, coat: .3 }, damast: { t: 'quatrefoil_jacquard_fabric', r: 1, sheen: [.4, .08, .08] }, damast_blau: { t: 'quatrefoil_jacquard_fabric', r: 1, sheen: [.08, .14, .4] }, mosaik: { t: 'marble_mosaic_tiles', r: .4, coat: .2 }, koralle: { t: 'coral_ground_02', r: 1 }, mosaikboden: { t: 'old_mosaic_floor', r: .36, coat: .25 }, marmorfliesen: { t: 'marmorboden', r: .75, m: 1, keepMetal: true }, klippe: { t: 'rock_face_03', r: 1 },
  pet_rosa: { c: [.72, .14, .3], r: .55, two: true }, pet_blau: { c: [.12, .2, .7], r: .55, two: true }, pet_orange: { c: [.85, .28, .03], r: .55, two: true }, pet_gelb: { c: [.88, .66, .07], r: .55, two: true }, pet_weiss: { c: [.85, .85, .8], r: .55, two: true }, pet_rot: { c: [.6, .035, .035], r: .55, two: true },
  schirm: { c: [.78, .76, .68], r: .95 }, gold: { t: 'blue_metal_plate', tex: false, c: [1, .72, .3], m: 1, r: .4, n: .3 }, silver: { t: 'blue_metal_plate', tex: false, c: [.86, .87, .88], m: 1, r: .4, n: .3 }, glas_farbe: { c: [.6, .8, .85], r: .05, a: .45 }, spiegel: { c: [.92, .95, .95], m: 1, r: .02 }, night: { c: [.012, .02, .07], r: .5 }, ivory: { c: [.82, .75, .6], r: .35, coat: .3 }, plaster_red: { t: 'white_plaster_02', c: [.42, .1, .08], r: 1 }, plaster_night: { t: 'white_plaster_02', c: [.06, .1, .24], r: 1 },
};
export class Materials {
  private cache = new Map<string, PBRMaterial>(); private tex = new Map<string, Texture>(); lmA?: Texture; lmB?: Texture; ph: Record<string, any> = {}; lamps: PBRMaterial[] = [];
  constructor(private scene: Scene, public q: { normals: boolean; aniso: number; caustics: boolean; clearcoat: boolean; small: boolean }) {}
  texture(url: string, srgb = false) { let t = this.tex.get(url); if (!t) { t = new Texture(bildUrl(url), this.scene, { invertY: false, samplingMode: Texture.TRILINEAR_SAMPLINGMODE, noMipmap: false }); t.gammaSpace = srgb; t.anisotropicFilteringLevel = this.q.aniso; this.tex.set(url, t); } return t; }
  async load(level: string) {
    await vorbereiten();
    if (!Object.keys(this.ph).length) this.ph = await (await fetch('assets/props/materials.json')).json();
    this.lmA?.dispose(); this.lmB?.dispose(); const f = (k: string) => { const t = new Texture(`assets/${level}/lm${k}${this.q.small ? '_s' : ''}.webp`, this.scene, { invertY: false, samplingMode: Texture.TRILINEAR_SAMPLINGMODE }); t.gammaSpace = false; t.wrapU = t.wrapV = Constants.TEXTURE_CLAMP_ADDRESSMODE; t.anisotropicFilteringLevel = 4; return t; };
    this.lmA = f('A'); this.lmB = f('B');
  }
  get(name: string, kind: BakeKind): PBRMaterial {
    const key = name + '|' + kind; let m = this.cache.get(key); if (m) return m;
    m = new PBRMaterial(key, this.scene); m.backFaceCulling = true; m.metallic = 0; m.roughness = .6; m.environmentIntensity = 1; m.maxSimultaneousLights = 3; m.enableSpecularAntiAliasing = true;
    if (name.startsWith('ph_')) {
      const e = this.ph[name.slice(3)] ?? {}; if (e.diff) m.albedoTexture = this.texture('assets/props/' + e.diff, true); if (e.col) m.albedoColor = new Color3(e.col[0], e.col[1], e.col[2]); m.metallic = e.metallicFactor ?? 1; m.roughness = e.roughnessFactor ?? 1;
      if (e.arm) this.arm(m, this.texture('assets/props/' + e.arm)); else { m.metallic = e.metallicFactor ?? 0; }
      if (e.nor && this.q.normals) { m.bumpTexture = this.texture('assets/props/' + e.nor); this.gl(m); }
      m.backFaceCulling = !e.two; m.twoSidedLighting = !!e.two;
      if (e.alpha === 'MASK') { m.albedoTexture!.hasAlpha = true; m.transparencyMode = PBRMaterial.PBRMATERIAL_ALPHATEST; m.alphaCutOff = .4; }
      if (e.alpha === 'BLEND' || e.glass) { m.alpha = .22; m.transparencyMode = PBRMaterial.PBRMATERIAL_ALPHABLEND; m.albedoTexture = null; m.metallic = 0; m.roughness = .05; }
      if (/bulb|_lamp$/.test(name)) { m.emissiveColor = new Color3(1, .66, .34); this.lamps.push(m); }
    } else if (name === 'floor_hall') {
      m.albedoTexture = this.texture('assets/tex/floor_hall_diff.webp', true); this.arm(m, this.texture('assets/tex/floor_hall_arm.webp')); m.metallic = 1; m.roughness = .38; if (this.q.clearcoat) { m.clearCoat.isEnabled = true; m.clearCoat.intensity = .6; m.clearCoat.roughness = .06; }
    } else {
      const d = D[name] ?? { c: [.6, .55, .5] }; let c = d.c ?? [1, 1, 1]; const zi = (F.ziel as any)[name], av = d.t && d.tex !== false ? (F.avg as any)[d.t] : null; if (zi && av) c = zi.map((v: number, i: number) => Math.min(24, v * 1.25 / av[i])) as any; m.albedoColor = new Color3(...c); m.metallic = d.m ?? 0; m.roughness = d.r ?? .8;
      if (d.t) { if (d.tex !== false) m.albedoTexture = this.texture(`assets/tex/${d.t}_diff.webp`, true); this.arm(m, this.texture(`assets/tex/${d.t}_arm.webp`)); if (!d.keepMetal) m.useMetallnessFromMetallicTextureBlue = false; else m.metallic = 1; if (this.q.normals) { m.bumpTexture = this.texture(`assets/tex/${d.t}_nor.webp`); m.bumpTexture.level = d.n ?? 1; this.gl(m); } }
      if (d.sheen && this.q.clearcoat) { m.sheen.isEnabled = true; m.sheen.color = new Color3(...d.sheen); m.sheen.roughness = .5; }
      if (d.coat && this.q.clearcoat) { m.clearCoat.isEnabled = true; m.clearCoat.intensity = d.coat; m.clearCoat.roughness = .12; }
      if (d.e) { m.emissiveColor = new Color3(...d.e); if (name === 'bulb' || name === 'lamp_teal') this.lamps.push(m); }
      if (d.two) { m.backFaceCulling = false; m.twoSidedLighting = true; }
      if (d.a) { m.alpha = d.a; m.transparencyMode = PBRMaterial.PBRMATERIAL_ALPHABLEND; m.backFaceCulling = false; m.useRadianceOverAlpha = true; m.useSpecularOverAlpha = true; if (name === 'glass_sea') { m.environmentIntensity = .5; } }
    }
    if (kind === 'VC' && m.alpha < 1) kind = 'none';
    new BakedLight(m, kind, this.lmA, this.lmB, this.q.caustics && kind !== 'none');
    this.cache.set(key, m); return m;
  }
  private arm(m: PBRMaterial, t: BaseTexture) { m.metallicTexture = t; m.useRoughnessFromMetallicTextureAlpha = false; m.useRoughnessFromMetallicTextureGreen = true; m.useMetallnessFromMetallicTextureBlue = true; m.useAmbientOcclusionFromMetallicTextureRed = true; }
  private gl(m: PBRMaterial) { m.invertNormalMapX = false; m.invertNormalMapY = false; }
  dispose() { this.cache.forEach(m => m.dispose()); this.tex.forEach(t => t.dispose()); this.cache.clear(); this.tex.clear(); this.lamps = []; }
}
