import { Mesh, ShaderMaterial, Effect, type Scene, Vector4, VertexData, Vector3, Color3, SceneLoader, type AbstractMesh, Matrix, Quaternion, Constants } from '@babylonjs/core';
import { Light } from './light';
import type { Q } from './quality';
const FOG = `uniform vec3 eye; uniform float time; uniform vec4 wave; uniform float glow;
const vec3 SONNE=vec3(.27,.93,-.25);
vec3 sea(vec3 d){float u=clamp(d.y*.5+.5,0.,1.);vec3 c=mix(vec3(.0015,.008,.018),vec3(.006,.050,.085),smoothstep(.12,.52,u));c=mix(c,vec3(.018,.150,.205),smoothstep(.46,.80,u));float s=max(dot(d,SONNE),0.);c+=vec3(.05,.30,.34)*pow(s,5.)+vec3(.35,.75,.70)*pow(s,40.)*.7;return c;}
vec3 aus(vec3 c){
#ifdef LINEAR
return c;
#else
return pow(c,vec3(1./2.2));
#endif
}
vec3 fogit(vec3 c,vec3 p){vec3 v=p-eye;float d=length(v);vec3 ab=exp(-d*vec3(.034,.0145,.0125));return mix(sea(v/d),c*ab,exp(-d*.0088));}
float hash(float n){return fract(sin(n)*43758.5453);}`;
Object.assign(Effect.ShadersStore, {
  seaDomeVertexShader: `precision highp float;attribute vec3 position;uniform mat4 worldViewProjection;varying vec3 vP;void main(){vP=position;gl_Position=worldViewProjection*vec4(position,1.);}`,
  seaDomeFragmentShader: `precision highp float;varying vec3 vP;${FOG}
void main(){vec3 d=normalize(vP);vec3 c=sea(d);float h=max(d.y,0.);if(h>.02){vec2 q=d.xz/(h+.12)-SONNE.xz/(SONNE.y+.12);float a=atan(q.y,q.x);float r=(.5+.5*sin(a*13.+time*.10))*(.5+.5*sin(a*29.-time*.07+1.3))*(.6+.4*sin(a*61.+time*.05));c+=vec3(.05,.22,.25)*r*smoothstep(.02,.55,h)*exp(-length(q)*.42)*1.5;vec2 w=d.xz/(h+.05)*5.;float k=sin(w.x+sin(w.y*1.3+time*.5)*1.2)*sin(w.y*1.1+cos(w.x*.9-time*.4)*1.4);c+=vec3(.10,.30,.30)*pow(.5+.5*k,5.)*smoothstep(.55,.95,h);}gl_FragColor=vec4(aus(c),1.);}`,
  cityVertexShader: `precision highp float;attribute vec3 position;attribute vec3 normal;attribute vec2 uv;attribute vec4 color;uniform mat4 world;uniform mat4 viewProjection;uniform float time;varying vec3 vW;varying vec3 vN;varying vec2 vU;varying vec4 vC;
void main(){vec4 p=world*vec4(position,1.);if(color.a<.3){p.x+=sin(time*.7+p.y*.35+p.z*.3)*.12*max(0.,uv.y);p.z+=cos(time*.6+p.y*.3+p.x*.2)*.1*max(0.,uv.y);}vW=p.xyz;vN=normalize(mat3(world)*normal);vU=uv;vC=color;gl_Position=viewProjection*p;}`,
  cityFragmentShader: `precision highp float;uniform vec4 frei;uniform float unten;varying vec3 vW;varying vec3 vN;varying vec2 vU;varying vec4 vC;${FOG}
void main(){if(vW.y<unten)discard;if(vW.x>frei.x&&vW.x<frei.y&&vW.z>frei.z&&vW.z<frei.w)discard;vec3 n=normalize(vN);float up=n.y*.5+.5;vec3 amb=mix(vec3(.05,.10,.12),vec3(.55,1.05,1.15),up*up);float ca=pow(.5+.5*sin(vW.x*.9+sin(vW.z*.7+time*.6)*1.4+time*.4)*sin(vW.z*.8+cos(vW.x*.6-time*.5)*1.3),4.)*max(n.y,0.);
vec3 e=vec3(0.);vec3 c=vC.rgb*(amb*.55+vec3(.3,.6,.65)*ca*.7);
if(vC.a>.6&&vC.a<.95){float w=smoothstep(0.,14.,wave.w-distance(vW.xz,wave.xz)-hash(floor(vU.x))*16.);float on=step(hash(floor(vU.x)*1.7+3.),.12+.75*w);float tw=.85+.15*sin(time*(.4+hash(vU.x)*.7)+vU.x);e=mix(vec3(1.,.62,.26),vec3(.35,.9,1.),step(.9,hash(vU.x*2.3)));e*=on*tw*2.2;}
if(vC.a>.95)e=vec3(1.,.66,.28)*(.12+glow*2.4);
gl_FragColor=vec4(aus(fogit(c,vW)+e*exp(-distance(vW,eye)*vec3(.0085,.0095,.012))),1.);}`,
  fishVertexShader: `precision highp float;attribute vec3 position;attribute vec3 normal;attribute vec4 fa;attribute vec4 fb;uniform mat4 viewProjection;uniform float time;varying vec3 vW;varying vec3 vN;varying float vS;
vec3 path(float t,vec4 a,vec4 b){float w=b.y;return vec3(a.x+cos(t*w+b.x)*a.w,a.y+sin(t*w*1.7+b.x*3.)*2.2,a.z+sin(t*w+b.x)*a.w*.8);}
void main(){float t=time+fb.w;vec3 c=path(t,fa,fb);vec3 f=normalize(path(t+.4,fa,fb)-c);vec3 r=normalize(cross(vec3(0.,1.,0.),f));vec3 u=cross(f,r);vec3 off=vec3(sin(fb.w*17.),sin(fb.w*31.)*.6,cos(fb.w*23.))*(1.6+1.2*sin(fb.w*7.+time*.3));float s=fb.z;vec3 p=position;p.x+=sin(p.z*4.+time*9.+fb.w*40.)*.09*(.6-p.z);
vec3 w=c+off+(r*p.x+u*p.y+f*p.z)*s;vW=w;vN=r*normal.x+u*normal.y+f*normal.z;vS=fb.w;gl_Position=viewProjection*vec4(w,1.);}`,
  fishFragmentShader: `precision highp float;varying vec3 vW;varying vec3 vN;varying float vS;${FOG}
void main(){vec3 n=normalize(vN);float l=.35+.65*max(0.,n.y);vec3 v=normalize(eye-vW);float s=pow(max(0.,dot(reflect(-v,n),normalize(vec3(.2,1.,.1)))),12.);vec3 c=mix(vec3(.16,.32,.38),vec3(.55,.4,.2),step(.8,fract(vS*3.7)))*l*1.3+vec3(.5,.8,.8)*s;gl_FragColor=vec4(aus(fogit(c,vW)),1.);}`,
  walVertexShader: `precision highp float;attribute vec3 position;attribute vec3 normal;uniform mat4 world;uniform mat4 viewProjection;uniform float time;varying vec3 vW;varying vec3 vN;varying vec3 vP;
void main(){vec3 p=position;float t=clamp((p.z+7.)/14.,0.,1.);float am=.12+1.15*pow(1.-t,2.);p.y+=sin(time*.75+t*4.2)*am;if(abs(p.x)>1.4&&t>.45)p.y+=sin(time*.5)*.22*(abs(p.x)-1.4);vP=position;vec4 w=world*vec4(p,1.);vW=w.xyz;vN=mat3(world)*normal;gl_Position=viewProjection*w;}`,
  walFragmentShader: `precision highp float;varying vec3 vW;varying vec3 vN;varying vec3 vP;${FOG}
void main(){vec3 n=normalize(vN);float bauch=smoothstep(.25,-.45,vP.y+.12*sin(vP.z*1.7))*smoothstep(-3.5,1.,vP.z);float rille=bauch*smoothstep(.55,.95,abs(sin(vP.x*13.)))*.4;float fl=.85+.15*sin(vP.x*9.+sin(vP.z*5.)*2.)*sin(vP.z*7.3+vP.y*6.);vec3 a=mix(vec3(.07,.13,.17)*fl,vec3(.42,.52,.54),bauch)*(1.-rille);float ca=pow(.5+.5*sin(vW.x*1.7+sin(vW.z*1.3+time*.7)*1.3)*sin(vW.z*1.9+cos(vW.x*1.2-time*.5)),4.)*max(n.y,0.);vec3 l=mix(vec3(.10,.24,.30),vec3(.7,1.35,1.5),pow(n.y*.5+.5,1.6))+vec3(.5,.9,.9)*ca+vec3(.9,.62,.3)*max(0.,-n.y)*glow*.35;vec3 v=normalize(eye-vW);vec3 c=a*l+vec3(.12,.3,.36)*pow(1.-abs(dot(n,v)),3.)*.7;gl_FragColor=vec4(aus(fogit(c,vW)),1.);}`,
  moteVertexShader: `precision highp float;attribute vec3 position;uniform mat4 viewProjection;uniform mat4 view;uniform float time;uniform float size;uniform vec3 eye;uniform vec3 box;varying float vA;
void main(){vec3 p=position;float k=fract(sin(dot(p.xy,vec2(12.9,78.2)))*43758.5);p+=vec3(sin(time*.13+k*40.),time*.02*(k-.3)+sin(time*.1+k*20.)*.3,cos(time*.11+k*30.))*.6;p=mod(p-eye+box*.5,box)-box*.5+eye;vec4 v=view*vec4(p,1.);gl_Position=viewProjection*vec4(p,1.);float d=max(.3,-v.z);gl_PointSize=clamp(size*(.4+k)/d,1.,22.);vA=(.25+.75*k)*smoothstep(.3,1.2,d)*smoothstep(box.x*.5,box.x*.3,d);}`,
  moteFragmentShader: `precision highp float;varying float vA;uniform vec3 col;uniform float alpha;void main(){vec2 q=gl_PointCoord-.5;float a=smoothstep(.5,.0,length(q));gl_FragColor=vec4(col,a*a*vA*alpha);}`,
  rayVertexShader: `precision highp float;attribute vec3 position;attribute vec2 uv;uniform mat4 world;uniform mat4 viewProjection;varying vec2 vU;varying vec3 vW;void main(){vU=uv;vec4 p=world*vec4(position,1.);vW=p.xyz;gl_Position=viewProjection*p;}`,
  rayFragmentShader: `precision highp float;varying vec2 vU;varying vec3 vW;uniform float time;uniform vec3 col;uniform float power;uniform vec3 eye;void main(){vec3 pn=normalize(cross(dFdx(vW),dFdy(vW)));float fa=smoothstep(.12,.6,abs(dot(pn,normalize(eye-vW))));float s=.55+.45*sin(vU.x*21.+time*.21)*sin(vU.x*47.-time*.13);float e=smoothstep(0.,.18,vU.x)*smoothstep(1.,.82,vU.x);float f=pow(1.-vU.y,1.5)*smoothstep(0.,.05,vU.y);float near=smoothstep(.4,2.5,distance(vW,eye));gl_FragColor=vec4(col,s*e*f*near*power*fa);}`,
  haloVertexShader: `precision highp float;attribute vec3 position;attribute vec4 fa;uniform mat4 view;uniform mat4 projection;uniform vec4 wave;uniform vec2 px;varying float vA;varying vec2 vQ;void main(){vQ=position.xy;vec4 v=view*vec4(fa.xyz,1.);float w=smoothstep(0.,1.5,wave.w-distance(fa.xyz,wave.xyz));vA=max(w,.42);v.xyz+=vec3(position.xy*fa.w*2.2,0.)+normalize(-v.xyz)*.12;gl_Position=projection*v;}`,
  haloFragmentShader: `precision highp float;varying float vA;varying vec2 vQ;uniform float power;void main(){float r=length(vQ);float a=exp(-r*r*5.)*(1.-smoothstep(.7,1.,r))+.6*exp(-r*r*45.);gl_FragColor=vec4(vec3(1.,.66,.33),a*vA*power);}`,
});
function fishMesh(scene: Scene) { // Spindelkörper mit Flossen
  const pos: number[] = [], idx: number[] = []; const S = [[-.62, .02, .012], [-.35, .09, .035], [0, .17, .06], [.3, .13, .05], [.5, .02, .01]]; const n = 6;
  for (const [z, h, w] of S) for (let k = 0; k < n; k++) { const a = k / n * Math.PI * 2; pos.push(Math.cos(a) * w, Math.sin(a) * h, z); }
  for (let i = 0; i < S.length - 1; i++) for (let k = 0; k < n; k++) { const a = i * n + k, b = i * n + (k + 1) % n; idx.push(a, a + n, b, b, a + n, b + n); }
  const f = (p: number[][]) => { const b = pos.length / 3; p.forEach(q => pos.push(...q)); for (let i = 1; i < p.length - 1; i++) idx.push(b, b + i, b + i + 1); }; f([[0, 0, -.55], [0, .2, -.88], [0, .04, -.76], [0, -.2, -.88]]); f([[0, .15, .1], [0, .3, -.12], [0, .11, -.25]]); f([[0, -.14, .05], [0, -.25, -.12], [0, -.1, -.2]]);
  const m = new Mesh('fisch', scene); const v = new VertexData(); v.positions = pos; v.indices = idx; const nn: number[] = []; VertexData.ComputeNormals(pos, idx, nn); v.normals = nn; v.applyToMesh(m); return m;
}
export class Ocean {
  /** Für den Bodenspiegel: blendet alles unterhalb dieser Höhe aus. */
  unten(y: number) { this.stadt?.setFloat('unten', y); }
  /** Hält den Grundriss x0, x1, z0, z1 von Pflanzen frei. */
  frei(a: number, b: number, c: number, d: number) { this.stadt?.setVector4('frei', new Vector4(a, b, c, d)); } private stadt?: ShaderMaterial;
  private linear = false; mats: ShaderMaterial[] = []; meshes: AbstractMesh[] = []; glow = 0; cityWave: [number, number, number, number] = [0, 0, 0, 0]; signal: number | null = null; whale?: AbstractMesh; rayMat?: ShaderMaterial; halo?: ShaderMaterial;
  constructor(private scene: Scene, private q: Q, private reduced: () => boolean) { this.linear = q.post;
    const dome = new Mesh('dome', scene); const v = VertexData.CreateSphere({ diameter: 700, segments: 24, sideOrientation: Mesh.BACKSIDE }); v.applyToMesh(dome); dome.infiniteDistance = true; dome.material = this.mat('seaDome', ['position'], []); dome.isPickable = false; this.meshes.push(dome);
  }
  mat(n: string, attrs: string[], extra: string[], opt: any = {}) { const m = new ShaderMaterial(n, this.scene, { vertex: n, fragment: n }, { attributes: attrs, uniforms: ['world', 'worldViewProjection', 'viewProjection', 'view', 'projection', 'eye', 'time', 'wave', 'glow', ...extra], defines: this.linear ? ['#define LINEAR'] : [], ...opt }); m.backFaceCulling = false; this.mats.push(m); return m; }
  async city(url = 'assets/city/city.glb') {
    const r = await SceneLoader.ImportMeshAsync('', url, '', this.scene); const m = this.mat('city', ['position', 'normal', 'uv', 'color'], ['frei', 'unten']); m.setFloat('unten', -1e4); m.setVector4('frei', new Vector4(0, 0, 0, 0)); this.stadt = m;
    for (const x of r.meshes) { x.isPickable = false; if (x.getTotalVertices()) { x.material = m; (x as Mesh).hasVertexAlpha = false; x.alwaysSelectAsActiveMesh = false; x.freezeWorldMatrix(); this.meshes.push(x); } }
  }
  fish(centers: number[][], sizes = [.5, .9]) {
    const m = fishMesh(this.scene), n = this.reduced() ? Math.ceil(this.q.fish / 3) : this.q.fish; const A = new Float32Array(n * 4), B = new Float32Array(n * 4), M = new Float32Array(n * 16);
    for (let i = 0; i < n; i++) { const g = i % centers.length, c = centers[g]; A.set([c[0], c[1], c[2], c[3]], i * 4); B.set([g * 2.1, (.05 + (g % 3) * .018) * (g % 2 ? 1 : -1), sizes[0] + (sizes[1] - sizes[0]) * ((i * 7919 % 100) / 100), (i * .37) % 13], i * 4); Matrix.Identity().copyToArray(M, i * 16); }
    m.thinInstanceSetBuffer('matrix', M, 16, true); m.thinInstanceRegisterAttribute('fa', 4); m.thinInstanceRegisterAttribute('fb', 4); m.thinInstanceSetBuffer('fa', A, 4, true); m.thinInstanceSetBuffer('fb', B, 4, true); m.alwaysSelectAsActiveMesh = true; m.isPickable = false; m.material = this.mat('fish', ['position', 'normal', 'fa', 'fb'], []); this.meshes.push(m);
  }
  /** Ein Buckelwal, etwa 14 m lang, Kopf in +Z; Schwimmbewegung im Schattierer. */
  wal(): Mesh {
    const m = new Mesh('wal', this.scene), P: number[] = [], I: number[] = [], N = 28; const S: [number, number, number, number][] = [[7, .05, .04, -.15], [6.75, .42, .3, -.14], [6.1, .85, .62, -.1], [5, 1.22, .95, -.05], [3.6, 1.48, 1.28, 0], [2, 1.58, 1.42, 0], [.4, 1.5, 1.38, .02], [-1.2, 1.25, 1.2, .06], [-2.8, .92, .95, .1], [-4.2, .58, .68, .13], [-5.4, .3, .42, .14], [-6.2, .16, .26, .14], [-6.6, .1, .12, .14]];
    const fein: typeof S = []; for (let i = 0; i < S.length - 1; i++) for (let k = 0; k < 3; k++) { const u = k / 3, p0 = S[Math.max(0, i - 1)], p1 = S[i], p2 = S[i + 1], p3 = S[Math.min(S.length - 1, i + 2)]; fein.push([0, 1, 2, 3].map(q => .5 * (2 * p1[q] + (p2[q] - p0[q]) * u + (2 * p0[q] - 5 * p1[q] + 4 * p2[q] - p3[q]) * u * u + (3 * p1[q] - p0[q] - 3 * p2[q] + p3[q]) * u ** 3)) as any); } fein.push(S.at(-1)!);
    fein.forEach(([z, rx, ry, y]) => { for (let k = 0; k <= N; k++) { const a = k / N * Math.PI * 2; const yy = Math.sin(a); P.push(Math.cos(a) * Math.max(.03, rx), y + (yy < 0 ? yy * ry * (z > 0 ? 1.08 : .92) : yy * ry * .92), z); } }); for (let i = 0; i < fein.length - 1; i++) for (let k = 0; k < N; k++) { const a = i * (N + 1) + k, b = a + N + 1; I.push(a, b, a + 1, a + 1, b, b + 1); }
    const flosse = (r: number[][], d: number) => { for (const s of [1, -1]) { const o = P.length / 3; r.forEach(([x, y, z, t]) => { P.push(x * s, y + d * t, z, x * s, y - d * t, z); }); const n = r.length / 3; for (let i = 0; i < n - 1; i++) for (let j = 0; j < 2; j++) for (const q of [0, 1]) { const a = o + (i * 3 + j) * 2 + q, b = a + 2, c = a + 6, e = c + 2; I.push(a, c, b, b, c, e); } } };
    const reihe = (n: number, f: (u: number) => [number, number, number, number, number]) => Array.from({ length: n }, (_, i) => f(i / (n - 1))).flatMap(([x, y, z0, z1, t]) => [[x, y, z0, 0], [x, y, (z0 + z1) / 2, t], [x, y, z1, 0]]);
    flosse(reihe(9, u => { const x = 1.15 + 4.1 * u, z = 3.2 - 2.4 * u * u - .4 * u, b = .85 * (1 - u ** 3) + .06; return [x, -.65 - 1.0 * u, z + b * .5 + .07 * Math.sin(u * 34), z - b * .5, 1 - u * .8]; }), .16); flosse(reihe(9, u => { const x = .02 + 2.5 * u, z = -6.5 - .95 * u ** 1.5, b = 1.0 * (1 - u ** 2.4) + .04; return [x, .14 + .12 * u, z + b * .5 + .25 * (1 - u), z - b * .5 + .2 * (1 - u), 1 - u * .8]; }), .1); flosse(reihe(5, u => [.0 + .06 * (1 - u), 1.15 + .5 * u, -2.2 - .55 * u, -3.3 - .1 * u, 1 - u]), .01);
    const v = new VertexData(); v.positions = P; v.indices = I; const nn: number[] = []; VertexData.ComputeNormals(P, I, nn, { useRightHandedSystem: true }); for (let i = 0; i < fein.length; i++) { const a = i * (N + 1) * 3, b = a + N * 3; for (let q = 0; q < 3; q++) nn[a + q] = nn[b + q] = nn[a + q] + nn[b + q]; } let innen = 0; for (let k = 0; k <= N; k++) { const j = (15 * (N + 1) + k) * 3; innen += nn[j] * P[j] + nn[j + 1] * P[j + 1]; } if (innen < 0) for (let i = 0; i < nn.length; i++) nn[i] = -nn[i]; v.normals = nn; v.applyToMesh(m);
    const mt = this.mat('wal', ['position', 'normal'], []); m.material = mt; m.isPickable = false; m.alwaysSelectAsActiveMesh = true; this.meshes.push(m); return m;
  }
  motes(count: number, box: [number, number, number], col: [number, number, number], alpha: number, size: number) {
    if (!count || this.reduced()) return; const m = new Mesh('motes', this.scene), p: number[] = [], id: number[] = []; for (let i = 0; i < count; i++) { p.push(Math.random() * box[0], Math.random() * box[1], Math.random() * box[2]); id.push(i); } const v = new VertexData(); v.positions = p; v.indices = id; v.applyToMesh(m);
    const s = this.mat('mote', ['position'], ['size', 'box', 'col', 'alpha'], { needAlphaBlending: true }); s.fillMode = Constants.MATERIAL_PointListDrawMode; s.alphaMode = Constants.ALPHA_ADD; s.disableDepthWrite = true; s.setVector3('box', new Vector3(...box)); s.setColor3('col', new Color3(...col)); s.setFloat('alpha', alpha); s.setFloat('size', size); m.material = s; m.alwaysSelectAsActiveMesh = true; m.isPickable = false; this.meshes.push(m);
  }
  /** Weiche Lichtbahnen von einem Fenster in den Raum. */
  ray(from: Vector3, to: Vector3, w0: number, w1: number, power: number) {
    if (!this.q.rays) return; const d = to.subtract(from), side = Vector3.Cross(d, new Vector3(0, 1, 0)).normalize(), up = Vector3.Cross(side, d).normalize();
    if (!this.rayMat) { this.rayMat = this.mat('ray', ['position', 'uv'], ['col', 'power'], { needAlphaBlending: true }); this.rayMat.alphaMode = Constants.ALPHA_ADD; this.rayMat.disableDepthWrite = true; this.rayMat.setColor3('col', new Color3(.35, .72, .85)); this.rayMat.setFloat('power', power); }
    for (const s of [side, side.scale(.5).add(up.scale(.86)), side.scale(.5).subtract(up.scale(.86))]) { const m = new Mesh('ray', this.scene), v = new VertexData(); const c = [from.subtract(s.scale(w0)), from.add(s.scale(w0)), to.add(s.scale(w1)), to.subtract(s.scale(w1))]; v.positions = c.flatMap(p => [p.x, p.y, p.z]); v.uvs = [0, 0, 1, 0, 1, 1, 0, 1]; v.indices = [0, 1, 2, 0, 2, 3]; v.applyToMesh(m); m.material = this.rayMat; m.isPickable = false; this.meshes.push(m); }
  }
  /** Farbe und Stärke der Lichtbahnen, z. B. wenn die Gartensonne aufgeht. */
  strahlen(c: [number, number, number], power: number) { this.rayMat?.setColor3('col', new Color3(...c)); this.rayMat?.setFloat('power', power); }
  halos(list: number[][]) {
    const m = new Mesh('halo', this.scene), v = new VertexData(); v.positions = [-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]; v.indices = [0, 1, 2, 0, 2, 3]; v.applyToMesh(m); const l = list.filter(h => h[3] > 0), A = new Float32Array(l.length * 4), M = new Float32Array(l.length * 16); l.forEach((h, i) => { A.set(h, i * 4); Matrix.Identity().copyToArray(M, i * 16); });
    m.thinInstanceSetBuffer('matrix', M, 16, true); m.thinInstanceRegisterAttribute('fa', 4); m.thinInstanceSetBuffer('fa', A, 4, true); m.alwaysSelectAsActiveMesh = true; m.isPickable = false; const s = this.mat('halo', ['position', 'fa'], ['power', 'px'], { needAlphaBlending: true }); s.alphaMode = Constants.ALPHA_ADD; s.disableDepthWrite = true; s.setFloat('power', .5); m.material = s; this.halo = s; this.meshes.push(m);
  }
  update(t: number) {
    const e = this.scene.activeCamera!.globalPosition; // Signal: dreimal kurz, Pause, zweimal lang (weiche Flanken, unter 2 Hz)
    const p = t % 13, seg = [[0, .7], [1.2, 1.9], [2.4, 3.1], [5, 6.8], [7.6, 9.4]]; let s = 0; for (const [a, b] of seg) s = Math.max(s, Math.min(1, Math.max(0, (p - a) / .22)) * Math.min(1, Math.max(0, (b - p) / .22 + .0))); this.glow = this.signal ?? s;
    for (const m of this.mats) { m.setVector3('eye', e); m.setFloat('time', t); const w = m.name === 'halo' ? Light.wave : this.cityWave; m.setVector4('wave', { x: w[0], y: w[1], z: w[2], w: w[3] } as any); m.setFloat('glow', this.glow); }
  }
  dispose() { this.meshes.forEach(m => m.dispose()); this.mats.forEach(m => m.dispose()); }
}
export { Quaternion };
