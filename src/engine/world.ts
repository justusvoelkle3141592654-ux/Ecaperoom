import { Scene, AbstractEngine, SceneLoader, HavokPlugin, Vector3, Quaternion, HDRCubeTexture, PBRMaterial, DynamicTexture, VertexData, Color3, Color4, DefaultRenderingPipeline, MirrorTexture, Plane, SSAO2RenderingPipeline, ImageProcessingConfiguration, SpotLight, ShadowGenerator, PhysicsAggregate, PhysicsShapeType, TransformNode, Mesh, MeshBuilder, PhysicsMotionType, PhysicsBody, PhysicsShapeBox, Ray, type AbstractMesh, RawTexture, Constants, MeshoptCompression, Matrix, HemisphericLight, Texture } from '@babylonjs/core';
import '@babylonjs/loaders/glTF';
import HavokPhysics from '@babylonjs/havok';
import havokWasm from '@babylonjs/havok/lib/esm/HavokPhysics.wasm?url';
import { Materials } from './materials'; import { Light, Boden, BakedLight, type BakeKind } from './light'; import { Ocean } from './ocean'; import { Player, type View } from './player'; import { QUALITY, type Q, DynRes, type Tier } from './quality';
import { settings, onSettings } from '../settings';
import { type C2, paper, wrap, docCanvas } from '../draw'; import { DOCS, docText, type Diff } from '../../shared/core';
export interface Info { colliders: number[][]; views: View[]; anchors: Record<string, number[]>; halos: number[][] }
interface Anim { n: TransformNode; q0: Quaternion; axis: Vector3; cur: number; to: number; k: number }
interface Mover { n: TransformNode; p0: Vector3; cur: Vector3; to: Vector3; k: number }
let hk: any = null;
export const X = new Vector3(1, 0, 0), Y = new Vector3(0, 1, 0), Z = new Vector3(0, 0, 1);
/** Eine geladene Spielwelt: Szene, Licht, Physik, bewegliche Teile und Beschriftungen. */
export class World {
  scene: Scene; spiegel?: MirrorTexture; mats!: Materials; ocean!: Ocean; player: Player; info: Info = { colliders: [], views: [], anchors: {}, halos: [] }; q: Q; res: DynRes; t = 0; nodes = new Map<string, TransformNode>(); envA?: HDRCubeTexture; envB?: HDRCubeTexture; pipe?: DefaultRenderingPipeline; ssao?: SSAO2RenderingPipeline; lamp!: SpotLight; shadow?: ShadowGenerator; onFrame: ((dt: number) => void)[] = []; dyn: { m: Mesh; a: PhysicsAggregate }[] = []; held: { m: Mesh; a: PhysicsAggregate } | null = null; lampOn = false; lit = false; inspecting = false;
  private rots = new Map<string, Anim>(); private movs = new Map<string, Mover>(); private cvs = new Map<string, { t: DynamicTexture; key: string }>(); private doors = new Map<string, { bodies: PhysicsBody[]; open: boolean; pos: Vector3 }>(); private lastEnv = -1; off?: () => void;
  constructor(public engine: AbstractEngine, public tier: Tier) {
    this.q = QUALITY[tier]; Light.dunst = this.q.post ? .011 : 0; const s = (this.scene = new Scene(engine)); s.useRightHandedSystem = true; s.clearColor = new Color4(.004, .03, .045, 1); s.skipPointerMovePicking = true; s.autoClear = true; this.res = new DynRes(engine, this.q, settings.autoRes); this.player = new Player(s);
    const ip = s.imageProcessingConfiguration; ip.toneMappingEnabled = true; ip.toneMappingType = ImageProcessingConfiguration.TONEMAPPING_ACES; ip.contrast = 1.08;
    this.off = onSettings(() => { this.res.auto = settings.autoRes; this.applyLook(); }); this.applyLook();
  }
  applyLook() { this.scene.imageProcessingConfiguration.exposure = (this.q.post ? 1.15 : .95) * settings.bright; this.player.cam.fov = settings.fov * Math.PI / 180; if (this.pipe) this.pipe.depthOfFieldEnabled = settings.dof && this.tier >= 3 && !!this.player.closeup; }
  async physics() { hk ??= await HavokPhysics({ locateFile: () => havokWasm }); this.scene.enablePhysics(new Vector3(0, -9.81, 0), new HavokPlugin(true, hk)); }
  async load(level: string, prog: (f: number, t: string) => void) {
    MeshoptCompression.Configuration = { decoder: { url: new URL('assets/meshopt_decoder.js', document.baseURI).href } } as any;
    this.mats = new Materials(this.scene, this.q); prog(.05, 'Physik wird vorbereitet'); await this.physics(); await this.mats.load(level); this.info = await (await fetch(`assets/${level}/info.json`)).json(); prog(.12, 'Räume werden geladen');
    const mk = (k: string) => { const t = new HDRCubeTexture(`assets/${level}/env${k}.hdr`, this.scene, this.q.env, false, true, false, true, undefined, undefined, false, true); return t; }; this.envA = mk('0'); this.envB = mk('1'); this.scene.environmentTexture = this.envA;
    const fill = new HemisphericLight('fill', new Vector3(0, 1, 0), this.scene); fill.intensity = 0; // hält Glanz-Defines stabil
    const r = await SceneLoader.ImportMeshAsync('', `assets/${level}/${level}${this.q.lite ? '_lite' : ''}.glb`, '', this.scene, e => { if (e.lengthComputable) prog(.12 + .5 * e.loaded / e.total, 'Räume werden geladen'); });
    prog(.65, 'Materialien werden aufgetragen'); const olds = new Set<any>();
    for (const n of [...r.transformNodes, ...r.meshes]) { if (!this.nodes.has(n.name)) this.nodes.set(n.name, n as TransformNode); }
    for (const m of r.meshes as Mesh[]) {
      if (!m.getTotalVertices()) continue; const root = this.top(m); const nm = root.name; const kind: BakeKind = nm.startsWith('LM_') ? 'LM' : nm.startsWith('lib_') || nm.startsWith('GLASS') ? 'none' : m.isVerticesDataPresent('color') ? 'VC' : 'none'; m.useVertexColors = false; (m as any).hasVertexAlpha = false;
      const mn = m.material?.name ?? 'black'; if (nm.startsWith('LM_') && mn === 'floor_hall') this.floorUV(m);
      const old = m.material; if (nm.startsWith('cv_') || nm.startsWith('co_dest')) { /* Zeichenfläche folgt später */ } else m.material = this.mats.get(mn, kind); if (old) olds.add(old); m.receiveShadows = true; m.isPickable = !/^(GLASS|VC_)/.test(nm); /* Blattwerk und feste Möbel verdecken keine Klicks; das hält die Abfrage schnell */
      if (/^(LM|VC|GLASS)_/.test(nm)) { m.computeWorldMatrix(true); m.freezeWorldMatrix(); m.doNotSyncBoundingInfo = true; } if (nm.startsWith('lib_')) m.setEnabled(false);
      if (nm.startsWith('LM_')) { const a = new PhysicsAggregate(m, PhysicsShapeType.MESH, { mass: 0, friction: .6 }, this.scene); void a; }
    }
    olds.forEach(o => o.dispose(false, true)); for (const c of this.info.colliders) this.boxBody(c[0], c[1], c[2], c[3], c[4], c[5], c[6]);
    for (const [n, node] of this.nodes) if (n.startsWith('dyn_')) this.dynamic(node as Mesh);
    this.lamp = new SpotLight('lampe', new Vector3(0, 1.6, 0), new Vector3(0, 0, -1), 1.1, 9, this.scene); this.lamp.intensity = 0; this.lamp.diffuse = new Color3(1, .86, .66); this.lamp.range = 16;
    if (this.q.shadow) { this.lamp.shadowMinZ = .15; this.lamp.shadowMaxZ = 14; this.shadow = new ShadowGenerator(this.q.shadow, this.lamp); this.shadow.usePercentageCloserFiltering = true; this.shadow.bias = .0008; this.shadow.normalBias = .01; for (const m of r.meshes) if (m.getTotalVertices() && !/^(GLASS|lib_|cv_)/.test(this.top(m).name)) this.shadow.addShadowCaster(m, false); this.shadow.getShadowMap()!.refreshRate = 0; }
    this.ocean = new Ocean(this.scene, this.q, () => !settings.particles || settings.reduceMotion); prog(.75, 'Die Stadt erscheint'); await this.ocean.city(); this.scene.meshes.filter(m => m.name.startsWith('station_ext')).forEach(m => m.setEnabled(false)); this.ocean.halos(this.info.halos); this.bodenspiegel(); this.post(); prog(.85, 'Licht wird abgestimmt'); this.wave(0);
  }
  private top(m: AbstractMesh | TransformNode): TransformNode { let n: any = m; while (n.parent && n.parent.name !== '__root__' && n.parent.name !== 'Scene') n = n.parent; return n; }
  private floorUV(m: Mesh) { const u = m.getVerticesData('uv')!; for (let i = 0; i < u.length; i += 2) { u[i] = (u[i] + 8) / 16; u[i + 1] = 1 - (1 - u[i + 1] + 15) / 30; } m.setVerticesData('uv', u); }
  /** Polierte Böden zeigen den Raum: Er wird ein zweites Mal von unter dem Boden gezeichnet. */
  private bodenspiegel() {
    Boden.tex = null; if (!this.q.spiegel) return; const s = this.scene; Boden.leer = new RawTexture(new Uint8Array([0, 0, 0, 255]), 1, 1, Constants.TEXTUREFORMAT_RGBA, s, false, false);
    const g = this.q.spiegel, m = (this.spiegel = new MirrorTexture('boden', { width: Math.round(g * 1.6), height: g }, s, false, Constants.TEXTURETYPE_HALF_FLOAT, Texture.BILINEAR_SAMPLINGMODE, true)); m.noPrePassRenderer = true; m.mirrorPlane = new Plane(0, -1, 0, .012 + Boden.ebene); m.renderList = null; m.renderListPredicate = x => x.isEnabled() && x.isVisible && !/^(lib_|motes|ray)/.test(x.name); m.blurKernel = 5; m.activeCamera = this.player.cam;
    const e = this.engine; m.onBeforeRenderObservable.add(() => { Boden.aktiv = true; this.ocean.unten(0); }); m.onAfterRenderObservable.add(() => { Boden.aktiv = false; this.ocean.unten(-1e4); }); s.onBeforeRenderObservable.add(() => { Boden.breite = e.getRenderWidth(true); Boden.hoehe = e.getRenderHeight(true); }); s.customRenderTargets.push(m); Boden.tex = m; for (const x of s.materials) x.markDirty();
  }
  private post() {
    if (!this.q.post) return; const cam = this.player.cam, s = this.scene;
    if (this.q.ssao) { const a = (this.ssao = new SSAO2RenderingPipeline('ao', s, { ssaoRatio: this.tier > 3 ? 1 : .5, blurRatio: 1 }, [cam], false)); a.radius = 1.1; a.totalStrength = 1.15; a.base = .05; a.samples = this.tier > 3 ? 20 : 12; a.maxZ = 60; a.minZAspect = .3; a.expensiveBlur = true; }
    const p = (this.pipe = new DefaultRenderingPipeline('p', true, s, [cam])); p.samples = this.q.msaa; p.fxaaEnabled = this.q.msaa < 4 || this.q.ssao; p.bloomEnabled = true; p.bloomThreshold = .9; p.bloomWeight = .34; p.bloomKernel = 72; p.bloomScale = .5; p.imageProcessingEnabled = true; p.imageProcessing.vignetteEnabled = !settings.contrast; p.imageProcessing.vignetteWeight = 1.9; p.imageProcessing.vignetteColor = new Color4(0, .012, .02, 0); p.sharpenEnabled = this.tier >= 3; p.sharpen.edgeAmount = .2; p.depthOfField.fStop = 3.2; p.depthOfField.focalLength = 40; p.depthOfField.focusDistance = 1300;
    if (this.tier >= 2 && !settings.reduceMotion) { p.grainEnabled = true; p.grain.intensity = 3.5; p.grain.animated = true; }
  }
  boxBody(x: number, y: number, z: number, sx: number, sy: number, sz: number, ry = 0) { const n = new TransformNode('col', this.scene); n.position.set(x, y, z); n.rotationQuaternion = Quaternion.RotationAxis(Y, ry); const b = new PhysicsBody(n, PhysicsMotionType.STATIC, false, this.scene); const s = new PhysicsShapeBox(Vector3.Zero(), Quaternion.Identity(), new Vector3(sx, sy, sz), this.scene); b.shape = s; b.setMassProperties({ mass: 0 }); return b; }
  /** Schräge für Treppen: führt entlang z von (z0, y0) nach (z1, y1). */
  rampe(x: number, z0: number, y0: number, z1: number, y1: number, w: number) { const l = Math.hypot(z1 - z0, y1 - y0), n = new TransformNode('rampe', this.scene); const q = Quaternion.RotationAxis(X, Math.atan2(-(y1 - y0), z1 - z0)); const up = new Vector3(0, 1, 0).applyRotationQuaternion(q); if (up.y < 0) up.scaleInPlace(-1); n.position = new Vector3(x, (y0 + y1) / 2, (z0 + z1) / 2).subtract(up.scale(.1)); n.rotationQuaternion = q; const b = new PhysicsBody(n, PhysicsMotionType.STATIC, false, this.scene); b.shape = new PhysicsShapeBox(Vector3.Zero(), Quaternion.Identity(), new Vector3(w, .2, l), this.scene); b.setMassProperties({ mass: 0 }); return b; }
  private dynamic(m: Mesh) {
    m.setParent(null); const ms = (m as any).getTotalVertices?.() ? [m] : (m.getChildMeshes() as Mesh[]); let lo = new Vector3(1e9, 1e9, 1e9), hi = lo.scale(-1); const inv = Matrix.Invert(m.computeWorldMatrix(true)); for (const c of ms) { const b = c.getBoundingInfo().boundingBox.vectorsWorld; for (const v of b) { const l = Vector3.TransformCoordinates(v, inv); lo = Vector3.Minimize(lo, l); hi = Vector3.Maximize(hi, l); } } const e = hi.subtract(lo), c = hi.add(lo).scale(.5); const vol = e.x * e.y * e.z;
    const a = new PhysicsAggregate(m, PhysicsShapeType.BOX, { mass: Math.min(14, Math.max(.4, vol * 260)), friction: .7, restitution: .12, extents: e, center: c }, this.scene); a.body.setLinearDamping(.15); a.body.setAngularDamping(.5); this.dyn.push({ m, a }); (m as any).dyn = true;
  }
  grab(m: Mesh | null) { this.held = m ? this.dyn.find(d => d.m === m) ?? null : null; if (this.held) this.held.a.body.setGravityFactor(0); }
  drop(throwIt = false) { const h = this.held; if (!h) return; h.a.body.setGravityFactor(1); if (throwIt) h.a.body.applyImpulse(this.player.forward().scale(3.2 * (h.a.body.getMassProperties().mass ?? 1)), h.m.getAbsolutePosition()); this.held = null; }
  // ---- Bewegliche Teile
  node(n: string) { return this.nodes.get(n); }
  rot(n: string, axis: Vector3, a: number, k = 8, snap = false) { const node = this.nodes.get(n); if (!node) return; let r = this.rots.get(n); if (!r) { r = { n: node, q0: (node.rotationQuaternion ?? Quaternion.FromEulerVector(node.rotation)).clone(), axis, cur: a, to: a, k }; this.rots.set(n, r); snap = true; } r.axis = axis; r.to = a; r.k = k; if (snap) r.cur = a; this.applyRot(r); }
  private applyRot(r: Anim) { r.n.rotationQuaternion = r.q0.multiply(Quaternion.RotationAxis(r.axis, r.cur)); }
  setz(n: string, x: number, y: number, z: number) { this.nodes.get(n)?.setAbsolutePosition(new Vector3(x, y, z)); }
  /** Setzt ein Fundstück auf eine Höhe. Nötig, wo die Möbel höher sind, als die gerechnete Szene annahm. */
  hoehe(n: string, y: number) { const k = this.nodes.get(n); if (!k) return; const p = k.getAbsolutePosition().clone(); p.y = y; k.setAbsolutePosition(p); }
  move(n: string, d: Vector3, k = 8, snap = false) { const node = this.nodes.get(n); if (!node) return; let r = this.movs.get(n); if (!r) { r = { n: node, p0: node.position.clone(), cur: d.clone(), to: d, k }; this.movs.set(n, r); snap = true; } r.to = d; r.k = k; if (snap) { r.cur = d.clone(); r.n.position = r.p0.add(r.cur); } }
  show(n: string, on: boolean) { this.nodes.get(n)?.setEnabled(on); }
  canvas(n: string, w: number, h: number, key: string, draw: (g: C2, w: number, h: number) => void, emissive = .1, round = false) {
    let c = this.cvs.get(n); if (c?.key === key) return; const m = this.nodes.get(n) as Mesh; if (!m) return;
    if (!c) { const t = new DynamicTexture(n, { width: w, height: h }, this.scene, true); t.anisotropicFilteringLevel = 8; const mt = new PBRMaterial('m_' + n, this.scene); mt.albedoTexture = t; mt.metallic = 0; mt.roughness = .62; mt.emissiveTexture = t; mt.emissiveColor = new Color3(emissive, emissive, emissive); mt.backFaceCulling = false; if (round) { t.hasAlpha = true; mt.transparencyMode = PBRMaterial.PBRMATERIAL_ALPHATEST; mt.alphaCutOff = .5; } const ms = (m as any).getTotalVertices?.() ? [m] : (m.getChildMeshes() as Mesh[]); const hasC = ms.every(x => x.isVerticesDataPresent('color')); new BakedLight(mt, hasC ? 'VC' : 'none', undefined, undefined, false); ms.forEach(x => (x.material = mt)); c = { t, key: '' }; this.cvs.set(n, c); }
    c.key = key; const g = c.t.getContext() as unknown as C2; g.save(); g.clearRect(0, 0, w, h); if (round) { g.beginPath(); g.arc(w / 2, h / 2, w / 2 - 1, 0, 7); g.clip(); } draw(g, w, h); g.restore(); c.t.update(false);
  }
  /** Beschreibt alle ausliegenden Blätter, für die ein Level keine eigene Zeichnung hat, mit ihrem echten Text. */
  papiere(d: Diff) {
    for (const [n, node] of [...this.nodes]) { if (!n.startsWith('doc_') || this.cvs.has(n)) continue; const id = n.slice(4), D = DOCS[id]; if (!D) continue; const m = [node, ...node.getChildMeshes()].find(x => (x as Mesh).material?.name.includes('canvas_paper')) as Mesh | undefined; if (!m) continue;
      const e = m.getBoundingInfo().boundingBox.extendSize, hh = Math.max(e.y, e.z), W = this.q.lite ? 256 : 512, H = Math.max(64, Math.round(W * hh / Math.max(.001, e.x))); const k = 'pap_' + id; this.nodes.set(k, m); const f = D.hand === 'maschine' ? '"Courier Prime"' : D.hand === 'schreib' ? 'Caveat' : '"La Belle Aurore"';
      const put = (bild?: CanvasImageSource & { width: number; height: number }) => this.canvas(k, W, H, `${d}${!!bild}`, (g, w, h) => { paper(g, w, h, '#cdb98a'); if (bild) { const q = Math.min(w / bild.width, h / bild.height) * .96; g.drawImage(bild, (w - bild.width * q) / 2, (h - bild.height * q) / 2, bild.width * q, bild.height * q); return; } g.fillStyle = '#4a1a10'; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.font = `${w * .066}px "Josefin Sans"`; g.fillText(D.title, w / 2, w * .12, w * .9); g.fillStyle = '#2a2030'; g.textAlign = 'left'; const t = docText(D, d), s = Math.max(w * .036, Math.min(w * .07, Math.sqrt(w * (h - w * .2) * 1.15 / (t.length + 60)))); g.font = `${s}px ${f}`; wrap(g, t.replace(/\n\n/g, '\n'), w * .07, w * .2, w * .86, s * 1.18); }, .06);
      if (!D.draw) put(); else if (D.draw.startsWith('foto:')) { const i = new Image(); i.onload = () => { if (!this.scene.isDisposed) put(i); }; i.src = `assets/photos/${D.draw.slice(5)}.webp`; } else { const c = docCanvas(D.draw, d); put(c ?? undefined); } }
  }
  /** Klont ein Bibliotheksteil an einen Anker (lokale Lage in Metern: rechts, oben, vor). */
  /** Zusätzliche Schautafel zur Laufzeit; Helligkeit folgt dem Licht des Raums (a = Meer, b = Lampen). */
  panel(n: string, anchor: string, x: number, y: number, z: number, w: number, h: number, a = .34, b = .4) { if (this.nodes.has(n)) return; const an = this.info.anchors[anchor]; const p = new TransformNode(n + '_p', this.scene); p.position.set(an[0], an[1], an[2]); p.rotationQuaternion = Quaternion.RotationAxis(Y, an[3]); const m = new Mesh(n, this.scene); const v = new VertexData(); v.positions = [-w / 2, -h / 2, 0, w / 2, -h / 2, 0, w / 2, h / 2, 0, -w / 2, h / 2, 0]; v.normals = [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1]; v.uvs = [0, 1, 1, 1, 1, 0, 0, 0]; v.indices = [0, 1, 2, 0, 2, 3]; v.colors = [0, 1, 2, 3].flatMap(() => [b, b * .85, b * .62, a]); v.applyToMesh(m); m.parent = p; m.position.set(x, y, z); this.nodes.set(n, m); }
  clone(lib: string, name: string, anchor: string, x: number, y: number, z = 0, scale = 1, eigen = false): TransformNode { const a = this.info.anchors[anchor]; const src = this.nodes.get('lib_' + lib)!; const p = new TransformNode(name, this.scene); p.position.set(a[0], a[1], a[2]); p.rotationQuaternion = Quaternion.RotationAxis(Y, a[3]); const c = src.instantiateHierarchy(null, eigen ? { doNotInstantiate: true } : undefined, (_s, cl) => { cl.name = name + '_g'; })! as TransformNode; c.setEnabled(true); c.getChildMeshes().forEach(m => m.setEnabled(true)); const h = new TransformNode(name, this.scene); h.parent = p; h.position.set(x, y, z); c.parent = h; c.position.setAll(0); c.rotationQuaternion = Quaternion.Identity(); c.scaling.setAll(scale); this.nodes.set(name, h); return h; }
  /** Dämpft sehr helle Werkstoffe eines Levels, damit sie im Licht nicht ausbleichen. */
  daempfe(re: RegExp, k: number) { for (const m of this.scene.materials as any[]) if (re.test(m.name) && m.albedoColor) m.albedoColor = m.albedoColor.scale(k); }
  /** Weltpunkt zu einer Lage am Anker (rechts, oben, zur Person hin). */
  punkt(anchor: string, x: number, y: number, z: number) { const a = this.info.anchors[anchor], c = Math.cos(a[3]), s = Math.sin(a[3]); return new Vector3(a[0] + x * c + z * s, a[1] + y, a[2] - x * s + z * c); }
  remove(name: string) { const n = this.nodes.get(name); if (!n) return; const p = n.parent as TransformNode; (p ?? n).dispose(); this.nodes.delete(name); this.rots.delete(name); this.movs.delete(name); }
  nameOf(m: AbstractMesh): string { let n: any = m; while (n) { const b = n.name?.replace(/_primitive\d+$/, '').replace(/_g$/, ''); if (b && this.nodes.has(b)) return b; n = n.parent; } return m.name; }
  // ---- Türen
  door(id: string, open: boolean, snap: boolean, near: boolean) {
    let d = this.doors.get(id); const l = this.nodes.get(`door_${id}_l`), r = this.nodes.get(`door_${id}_r`); if (!l || !r) return; if (!d) { const p = l.getAbsolutePosition().add(r.getAbsolutePosition()).scale(.5); d = { bodies: [], open: false, pos: p }; this.doors.set(id, d); }
    if (!open && !d.bodies.length) { const an = this.info.anchors['door_' + id]; d.bodies.push(an ? this.boxBody(d.pos.x, 1.5, d.pos.z, 1.95, 3, .12, an[3]) : this.boxBody(d.pos.x, 1.5, d.pos.z, .12, 3, 1.95)); } if (open && d.bodies.length) { d.bodies.forEach(b => b.dispose()); d.bodies = []; }
    const a = open && near ? 1.72 : 0; if (d.open !== !!a) { d.open = !!a; this.onDoor?.(d.pos, d.open); } this.rot(`door_${id}_l`, Y, a, 3.2, snap); this.rot(`door_${id}_r`, Y, -a, 3.2, snap);
  }
  onDoor?: (p: Vector3, open: boolean) => void; doorPos(id: string) { return this.doors.get(id)?.pos; }
  // ---- Licht
  wave(b: number, x = 0, y = 0, z = 0, r = 0) { this.lit = b > 0; Light.b = b; Light.wave = [x, y, z, r]; const k = r > 14 && b > 0 ? 1 : 0; if (k !== this.lastEnv && this.envA) { this.lastEnv = k; this.scene.environmentTexture = k ? this.envB! : this.envA; this.scene.environmentIntensity = k ? 1 : 1.0; } if (this.mats) for (const m of this.mats.lamps) m.emissiveIntensity = Math.max(1.5, .12 + 3.4 * Math.min(1, r / 20) * b); if (this.ocean?.halo) this.ocean.halo.setFloat('power', .34); }
  pick(x: number, y: number, far = 60) { const ray = this.scene.createPickingRay(x * (this.engine.getRenderWidth() / innerWidth) / 1, y * (this.engine.getRenderHeight() / innerHeight), Matrix.Identity(), this.player.cam); void ray; const c = this.engine.getRenderingCanvas()!.getBoundingClientRect(); const h = this.scene.pick(x - c.left, y - c.top, m => m.isPickable && m.isEnabled() && m.isVisible, false, this.player.cam); return h?.hit && h.distance < far ? h : null; }
  update(dt: number) {
    this.t += dt; Light.time = this.t % 1000; for (const r of this.rots.values()) if (r.cur !== r.to) { r.cur += (r.to - r.cur) * Math.min(1, dt * r.k); if (Math.abs(r.cur - r.to) < 1e-4) r.cur = r.to; this.applyRot(r); } for (const m of this.movs.values()) if (!m.cur.equals(m.to)) { m.cur = Vector3.Lerp(m.cur, m.to, Math.min(1, dt * m.k)); if (Vector3.DistanceSquared(m.cur, m.to) < 1e-7) m.cur = m.to.clone(); m.n.position = m.p0.add(m.cur); }
    this.player.update(dt); this.lamp.intensity += ((this.lampOn ? 38 : this.inspecting ? 16 : this.player.closeup && !this.lit ? 13 : 0) - this.lamp.intensity) * Math.min(1, dt * 5); { const e = (this.q.post ? 1.15 : .95) * settings.bright * (this.player.closeup && !this.lit && !this.lampOn ? 1.35 : 1), ip = this.scene.imageProcessingConfiguration; if (Math.abs(ip.exposure - e) > .004) ip.exposure += (e - ip.exposure) * Math.min(1, dt * 4); } if (this.lamp.intensity < .02) this.lamp.intensity = 0; this.lamp.specular.set(1, .9, .75).scaleToRef(this.lampOn ? 1 : 0, this.lamp.specular); const p = this.player.cam.position, f = this.player.forward(); if (this.lamp) { const fill = !this.lampOn; this.lamp.exponent = fill ? 1 : 9; this.lamp.shadowMinZ = fill ? 2.2 : .15; this.lamp.position.copyFrom(fill ? p.subtract(f.scale(2)).add(new Vector3(0, .5, 0)) : p.add(new Vector3(Math.cos(this.player.yaw) * .18, -.16, Math.sin(this.player.yaw) * .18))); this.lamp.direction.copyFrom(f); const sm = this.shadow?.getShadowMap(); if (sm) sm.refreshRate = this.lampOn ? 1 : 0; }
    if (this.held) { const h = this.held, tgt = p.add(f.scale(1.15)).add(new Vector3(0, -.12, 0)), c = h.m.getAbsolutePosition(); const d = tgt.subtract(c); if (d.length() > 2.6) this.drop(); else { h.a.body.setLinearVelocity(d.scale(9)); h.a.body.setAngularVelocity(h.a.body.getAngularVelocity().scale(.85)); } }
    this.ocean?.update(this.t); for (const fn of this.onFrame) fn(dt);
  }
  render() { this.scene.render(); }
  dispose() { this.off?.(); Boden.tex = null; this.ocean?.dispose(); this.scene.dispose(); }
}
export { Ray, Texture, MeshBuilder };
