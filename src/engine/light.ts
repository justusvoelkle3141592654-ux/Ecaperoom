import { MaterialPluginBase, type PBRMaterial, type Texture, type Scene, type UniformBuffer, MaterialDefines, type AbstractMesh } from '@babylonjs/core';
/** Globale Lichtlage: a = Grundzustand (Meereslicht), b = Lampen; die Lampen breiten sich als Welle aus. */
export const Light = { a: 1, b: 0.0, wave: [0, 0, 0, 0] as [number, number, number, number], time: 0, caust: 1, tint: [.55, .86, 1.0] as [number, number, number], flash: 0, /** Notlicht: So stark brennen die Lampen, bevor der Strom zurückkehrt. */ basis: .5, dunst: .011 };
/** Bodenspiegel: Bild des Raums von unten; ebene = Höhe des Bodens, aktiv = wird gerade selbst gezeichnet. */
export const Boden = { tex: null as Texture | null, leer: null as Texture | null, aktiv: false, ebene: 0, breite: 1, hoehe: 1 };
export type BakeKind = 'LM' | 'VC' | 'none';
class D extends MaterialDefines { BAKED = false; BAKELM = false; BAKEVC = false; BODEN = false; CAUST = false }
/** Ersetzt die diffuse Umgebungsbeleuchtung durch gebackenes Licht (Lightmap oder Punktfarben) und blendet zwei Lichtzustände. */
export class BakedLight extends MaterialPluginBase {
  constructor(m: PBRMaterial, public kind: BakeKind, public lmA?: Texture, public lmB?: Texture, public caustics = true) { super(m, 'Baked', 200, new D() as any, true, true); this._enable(true); }
  override getClassName() { return 'BakedLight'; }
  override prepareDefines(d: any, _s: Scene, _m: AbstractMesh) { d.BAKED = this.kind !== 'none'; d.BAKELM = this.kind === 'LM'; d.BAKEVC = this.kind === 'VC'; d.CAUST = this.caustics; d.BODEN = this.kind === 'LM' && !!Boden.tex; }
  override getAttributes(a: string[]) { if (this.kind === 'LM' && !a.includes('uv2')) a.push('uv2'); if (this.kind === 'VC' && !a.includes('color')) a.push('color'); }
  override getSamplers(s: string[]) { if (this.kind === 'LM') s.push('lmA', 'lmB', 'spiegelB'); }
  override getUniforms() { return { ubo: [{ name: 'uWave', size: 4, type: 'vec4' }, { name: 'uMix', size: 4, type: 'vec4' }, { name: 'uTint', size: 4, type: 'vec4' }, { name: 'uDunst', size: 4, type: 'vec4' }, { name: 'uBild', size: 4, type: 'vec4' }], fragment: 'uniform vec4 uWave; uniform vec4 uMix; uniform vec4 uTint; uniform vec4 uDunst; uniform vec4 uBild;' }; }
  override bindForSubMesh(u: UniformBuffer) {
    u.updateFloat4('uWave', ...Light.wave); u.updateFloat4('uMix', Light.a, Light.b, Light.time, Light.caust); u.updateFloat4('uTint', ...Light.tint, 0); u.updateFloat4('uDunst', Light.basis, Light.dunst, Boden.aktiv ? -999 : Boden.ebene, 0); if (this.kind === 'LM' && Boden.tex) { u.updateFloat4('uBild', 1 / Boden.breite, 1 / Boden.hoehe, 0, 0); u.setTexture('spiegelB', Boden.aktiv ? Boden.leer! : Boden.tex); }
    if (this.kind === 'LM' && this.lmA) { u.setTexture('lmA', this.lmA); u.setTexture('lmB', this.lmB!); }
  }
  override isReadyForSubMesh() { return this.kind !== 'LM' || (!!this.lmA?.isReady() && !!this.lmB?.isReady()); }
  override getActiveTextures(t: any[]) { if (this.lmA) t.push(this.lmA, this.lmB); }
  override getCustomCode(type: string): any {
    if (type === 'vertex') return {
      CUSTOM_VERTEX_DEFINITIONS: `#ifdef BAKELM\n#ifndef UV2\nattribute vec2 uv2;\n#endif\nvarying vec2 vBakeUV;\n#endif\n#ifdef BAKEVC\n#ifndef VERTEXCOLOR\nattribute vec4 color;\n#endif\nvarying vec4 vBake;\n#endif\n`,
      CUSTOM_VERTEX_MAIN_END: `#ifdef BAKELM\nvBakeUV=uv2;\n#endif\n#ifdef BAKEVC\nvBake=color;\n#endif\n`,
    };
    return {
      CUSTOM_FRAGMENT_DEFINITIONS: `#ifdef BAKELM\nvarying vec2 vBakeUV; uniform sampler2D lmA; uniform sampler2D lmB;\n#ifdef BODEN\nuniform sampler2D spiegelB;\n#endif\n#endif\n#ifdef BAKEVC\nvarying vec4 vBake;\n#endif
float causticF(vec2 q,float t){vec2 p=mod(q*2.1,6.28318)-250.;vec2 i=p;float c=1.;for(int n=0;n<4;n++){float s=t*.42*(1.-3.5/float(n+1));i=p+vec2(cos(s-i.x)+sin(s+i.y),sin(s-i.y)+cos(s+i.x));c+=1./length(vec2(p.x/(sin(i.x+s)/.005),p.y/(cos(i.y+s)/.005)));}c=1.17-pow(c/4.,1.4);return clamp(pow(abs(c),8.),0.,1.);}`,
      CUSTOM_FRAGMENT_BEFORE_FINALCOLORCOMPOSITION: `
#if defined(BAKED) && defined(REFLECTION)
vec3 irA; vec3 irB;
#ifdef BAKELM
irA=texture2D(lmA,vBakeUV).rgb; irB=texture2D(lmB,vBakeUV).rgb; irA*=irA*4.; irB*=irB*4.;
#else
irA=vBake.a*vBake.a*4.*uTint.rgb; irB=vBake.rgb*vBake.rgb*4.;
#endif
irA*=1.6*pow(max(dot(irA,vec3(.33)),1e-4),-.11); irB*=2.7*pow(max(dot(irB,vec3(.33)),1e-4),-.08);
float wv=smoothstep(0.,4.,uWave.w-distance(vPositionW,uWave.xyz));
vec3 gN=normalize(cross(dFdx(vPositionW),dFdy(vPositionW))); 
#ifdef CAUST
float cs=causticF(vPositionW.xz*.9+vPositionW.y*.35,uMix.z)*clamp(normalW.y*.8+.35,0.,1.)*uMix.w; irA*=.86+2.6*cs*smoothstep(.02,.5,dot(irA,vec3(.33)));
#endif
vec3 irr=irA*uMix.x+irB*max(uDunst.x,uMix.y*wv*1.35);
float detail=clamp(1.+dot(normalW-normalize(vNormalW),vec3(.35,.8,.45))*1.1,.45,1.6); irr*=detail; irr/=1.+max(dot(irr,vec3(.3,.55,.15))-1.,0.)*.55;
finalIrradiance=irr*surfaceAlbedo.rgb*aoOut.ambientOcclusionColor;
float lu=dot(irr,vec3(.3,.55,.15)); float me=1.-smoothstep(0.,.05,max(surfaceAlbedo.r,max(surfaceAlbedo.g,surfaceAlbedo.b))); finalRadianceScaled*=clamp(mix(.3,.8,me)+lu*1.5,0.,mix(1.25,1.7,me));
#ifdef BODEN
if(abs(vPositionW.y-uDunst.z)<.09&&gN.y*gN.y>.8){vec2 sp=gl_FragCoord.xy*uBild.xy; sp+=(normalW.xz-normalize(vNormalW).xz)*.045; float gl=smoothstep(.72,.2,roughness); vec3 sb=texture2D(spiegelB,sp).rgb; float fr=.05+.75*pow(1.-clamp(dot(normalize(vNormalW),viewDirectionW),0.,1.),4.); finalRadianceScaled=mix(finalRadianceScaled,min(sb,vec3(6.))*fr*1.5,gl*.92); finalIrradiance*=1.-gl*fr*.55;}
#endif
#endif
`,
      CUSTOM_FRAGMENT_BEFORE_FRAGCOLOR: `
#if defined(BAKED)
float dw=1.-exp(-distance(vPositionW,vEyePosition.xyz)*uDunst.y); finalColor.rgb=mix(finalColor.rgb,uTint.rgb*.085*uMix.x+vec3(.16,.10,.055)*max(uDunst.x,uMix.y*step(14.,uWave.w)),dw);
#endif
`,
    };
  }
}
