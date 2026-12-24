import { Effect, Mesh, MeshBuilder, Scene, Vector3, Vector4, VertexData, type Material } from '@babylonjs/core'; import type { World } from '../engine/world';
/** Meerespanorama im Observatorium: gebogener Schirm mit gerechneter Meeresoberfläche und vier Wetterlagen. */
Effect.ShadersStore.panoramaVertexShader = 'precision highp float;attribute vec3 position;attribute vec2 uv;uniform mat4 worldViewProjection;varying vec2 vU;void main(){vU=uv;gl_Position=worldViewProjection*vec4(position,1.);}';
Effect.ShadersStore.panoramaFragmentShader = `precision highp float;varying vec2 vU;uniform float time;uniform vec4 wetter;uniform float hell2;
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*ns(p);p=p*2.03+17.;a*=.5;}return s;}
vec3 himmel(vec2 d){float y=max(d.y,0.);vec3 c=wetter.x*mix(vec3(.62,.80,.90),vec3(.10,.32,.62),smoothstep(0.,.75,y))+wetter.y*mix(vec3(.62,.68,.73),vec3(.33,.42,.52),smoothstep(0.,.7,y))+wetter.z*mix(vec3(.33,.38,.42),vec3(.16,.20,.25),smoothstep(0.,.6,y))+wetter.w*mix(vec3(1.05,.50,.20),mix(vec3(.72,.30,.34),vec3(.13,.15,.36),smoothstep(.22,.75,y)),smoothstep(0.,.26,y));
vec2 s=vec2(-.55,wetter.x*.52+wetter.w*.07+wetter.y*.4+wetter.z*.4);float r=length(d-s);float hell=wetter.x+wetter.w*1.15;c+=hell*(vec3(1.,.93,.75)*wetter.x+vec3(1.,.55,.22)*wetter.w)*(exp(-r*r*900.)*2.2+exp(-r*5.)*.42);
vec2 q=vec2(d.x*2.6+time*.010,y*5.2/(y+.42));vec2 v=vec2(fb(q*1.7+3.),fb(q*1.9+9.));float n=fb(q*1.6+v*1.1)*1.12;float l=fb((q+vec2(-.05,.09))*1.6+v*1.1)*1.12;float kante=clamp((n-l)*3.2+.5,0.,1.);float deck=wetter.x*.30+wetter.y*.78+wetter.z+wetter.w*.45;float w=smoothstep(.70-deck*.42,.92-deck*.40,n)*smoothstep(0.,.07,y);
vec3 wc=wetter.x*vec3(.97,.97,.98)+wetter.y*mix(vec3(.88),vec3(.52,.56,.60),n)+wetter.z*mix(vec3(.38,.41,.45),vec3(.17,.19,.22),n)+wetter.w*mix(vec3(1.,.52,.30),vec3(.42,.22,.36),smoothstep(.0,.5,y));wc*=.62+.55*kante;return mix(c,wc,w*.94);}
void main(){vec2 d=vec2((vU.x-.5)*3.6,(vU.y-.47)*1.05);vec3 c;
if(d.y>0.)c=himmel(d);else{float z=.13/(-d.y+.006);vec2 p=vec2(d.x*z*9.,z*7.);float st=1.0+wetter.z*1.0+wetter.y*.4;float fern=exp(-z*.10);vec2 g=vec2(0.);float a=.5;vec2 k=p;for(int i=0;i<4;i++){float e=.06;float b=ns(k+time*vec2(.22,.75));g+=a*vec2(ns(k+vec2(e,0.)+time*vec2(.22,.75))-b,ns(k+vec2(0.,e)+time*vec2(.22,.75))-b)/e;k=mat2(1.6,1.2,-1.2,1.6)*k;a*=.52;}g*=st*fern;
float fr=clamp(.12+.85*pow(1.-clamp(-d.y*1.7+g.y*.10,0.,1.),4.),0.,1.);vec3 re=himmel(vec2(d.x+g.x*.10,abs(-d.y*.9+.02+g.y*.22)));vec3 ti=wetter.x*vec3(.02,.20,.30)+wetter.y*vec3(.05,.17,.22)+wetter.z*vec3(.05,.11,.14)+wetter.w*vec3(.08,.08,.18);c=mix(ti*(1.+g.y*.7),re,fr)*(1.+g.y*.20);
float gl=exp(-abs(d.x+.55+g.x*.05)*(5.+wetter.x*3.))*smoothstep(.45,1.15,g.y+g.x*.6+.35);c+=gl*(wetter.x*vec3(1.,.95,.8)*.7+wetter.w*vec3(1.,.5,.2)*.95);float sch=smoothstep(.62,.86,ns(p*1.7+time*vec2(.3,.9))*(.65+g.y*.3))*(wetter.z*.7+wetter.y*.18)*fern;c=mix(c,vec3(.78,.83,.85),sch);
c=mix(himmel(vec2(d.x,.01)),c,smoothstep(0.,.055,-d.y));}
if(wetter.z>.01){vec2 r=vec2(vU.x*620.+vU.y*34.,vU.y*4.+time*4.5);float t=step(.86,h2(vec2(floor(r.x),floor(r.y+h2(vec2(floor(r.x),3.))*9.))))*smoothstep(.0,.3,fract(r.y))*smoothstep(.5,.15,abs(fract(r.x)-.5));c=mix(c,vec3(.62,.70,.75),t*.17*wetter.z);c=mix(c,vec3(.40,.45,.49),wetter.z*.22);}
vec2 e=min(vU,1.-vU)*vec2(7.2,1.);c*=.72+.28*smoothstep(0.,.14,min(e.x,e.y));gl_FragColor=vec4(pow(max(c*hell2,0.),vec3(1.12)),1.);}`;
export const WETTER = ['Klarer Mittag', 'Wolken', 'Regen', 'Sonnenuntergang'];
export class Panorama {
  private w4 = new Vector4(1, 0, 0, 0); lage = 0; private m: ReturnType<World['ocean']['mat']>; private t = 0; private hand = false;
  constructor(private w: World, R = 8.74, y0 = 3.66, y1 = 4.92, grad = 34) {
    const sc: Scene = w.scene, N = 56, a1 = grad * Math.PI / 180, P: number[] = [], U: number[] = [], I: number[] = []; const an = (i: number) => -a1 + 2 * a1 * i / N, pt = (i: number, r: number, y: number) => new Vector3(Math.sin(an(i)) * r, y, Math.cos(an(i)) * r);
    for (let i = 0; i <= N; i++) for (const k of [0, 1]) { const p = pt(i, R, k ? y1 : y0); P.push(p.x, p.y, p.z); U.push(1 - i / N, k); } for (let i = 0; i < N; i++) { const q = i * 2; I.push(q, q + 1, q + 2, q + 1, q + 3, q + 2); }
    const s = new Mesh('panorama', sc), v = new VertexData(); v.positions = P; v.uvs = U; v.indices = I; v.applyToMesh(s); this.m = w.ocean.mat('panorama', ['position', 'uv'], ['wetter', 'hell2']); this.m.setFloat('hell2', w.q.post ? .72 : .95); this.m.setVector4('wetter', this.w4); s.material = this.m; s.freezeWorldMatrix();
    const brass = sc.materials.find(m => /^(brass|messing)/i.test(m.name)) as Material | undefined; const rand = (path: Vector3[], r: number) => { const t = MeshBuilder.CreateTube('panorama_rahmen', { path, radius: r, tessellation: 10, cap: Mesh.CAP_ALL }, sc); if (brass) t.material = brass; t.isPickable = false; t.freezeWorldMatrix(); };
    const bogen = (y: number, r = R - .02) => Array.from({ length: N + 1 }, (_, i) => pt(i, r, y)); rand(bogen(y0 - .03), .055); rand(bogen(y1 + .03), .055); rand(bogen(y0 - .11), .02); rand(bogen(y1 + .11), .02); for (const i of [0, N]) rand([pt(i, R - .02, y0 - .12), pt(i, R - .02, y1 + .12)], .06); for (let i = 7; i < N; i += 7) rand([pt(i, R - .015, y0), pt(i, R - .015, y1)], .012);
  }
  weiter() { this.lage = (this.lage + 1) % 4; this.t = 0; this.hand = true; return WETTER[this.lage]; }
  /** Ohne Zutun wechselt das Wetter alle 50 Sekunden; nach einer Berührung bleibt es drei Minuten stehen. */
  takt(dt: number) { this.t += dt; if (this.t > (this.hand ? 180 : 50)) { this.t = 0; this.hand = false; this.lage = (this.lage + 1) % 4; } const k = Math.min(1, dt * .6), z = this.w4; z.x += ((this.lage === 0 ? 1 : 0) - z.x) * k; z.y += ((this.lage === 1 ? 1 : 0) - z.y) * k; z.z += ((this.lage === 2 ? 1 : 0) - z.z) * k; z.w += ((this.lage === 3 ? 1 : 0) - z.w) * k; this.m.setVector4('wetter', z); }
}
