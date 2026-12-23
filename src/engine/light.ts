import { MaterialPluginBase, type PBRMaterial, type Texture, type Scene, type UniformBuffer, MaterialDefines, type AbstractMesh } from '@babylonjs/core';
/** Globale Lichtlage: a = Grundzustand (Meereslicht), b = Lampen; die Lampen breiten sich als Welle aus. */
export const Light = { a: 1, b: 0.0, wave: [0, 0, 0, 0] as [number, number, number, number], time: 0, caust: 1, tint: [.55, .86, 1.0] as [number, number, number], flash: 0 };
export type BakeKind = 'LM' | 'VC' | 'none';
class D extends MaterialDefines { BAKED = false; BAKELM = false; BAKEVC = false; CAUST = false }
/** Ersetzt die diffuse Umgebungsbeleuchtung durch gebackenes Licht (Lightmap oder Punktfarben) und blendet zwei Lichtzustände. */
export class BakedLight extends MaterialPluginBase {
  constructor(m: PBRMaterial, public kind: BakeKind, public lmA?: Texture, public lmB?: Texture, public caustics = true) { super(m, 'Baked', 200, new D() as any, true, true); this._enable(true); }
  override getClassName() { return 'BakedLight'; }
  override prepareDefines(d: any, _s: Scene, _m: AbstractMesh) { d.BAKED = this.kind !== 'none'; d.BAKELM = this.kind === 'LM'; d.BAKEVC = this.kind === 'VC'; d.CAUST = this.caustics; }
  override getAttributes(a: string[]) { if (this.kind === 'LM' && !a.includes('uv2')) a.push('uv2'); if (this.kind === 'VC' && !a.includes('color')) a.push('color'); }
  override getSamplers(s: string[]) { if (this.kind === 'LM') s.push('lmA', 'lmB'); }
  override getUniforms() { return { ubo: [{ name: 'uWave', size: 4, type: 'vec4' }, { name: 'uMix', size: 4, type: 'vec4' }, { name: 'uTint', size: 4, type: 'vec4' }], fragment: 'uniform vec4 uWave; uniform vec4 uMix; uniform vec4 uTint;' }; }
  override bindForSubMesh(u: UniformBuffer) {
    u.updateFloat4('uWave', ...Light.wave); u.updateFloat4('uMix', Light.a, Light.b, Light.time, Light.caust); u.updateFloat4('uTint', ...Light.tint, 0);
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
      CUSTOM_FRAGMENT_DEFINITIONS: `#ifdef BAKELM\nvarying vec2 vBakeUV; uniform sampler2D lmA; uniform sampler2D lmB;\n#endif\n#ifdef BAKEVC\nvarying vec4 vBake;\n#endif
float causticF(vec2 p,float t){mat2 m=mat2(-.66,.75,-.75,-.66);float a=1.;for(int i=0;i<3;i++){p=m*p*1.35;float f=float(i);p+=.35*vec2(sin(p.y*1.7+t*(.6+f*.2)),cos(p.x*1.5-t*(.5+f*.17)));a*=.55+.45*abs(sin(p.x*1.6+t*.3));a*=1.25;}return pow(clamp(1.-abs(a-.62)*2.1,0.,1.),3.);}`,
      CUSTOM_FRAGMENT_BEFORE_FINALCOLORCOMPOSITION: `
#if defined(BAKED) && defined(REFLECTION)
vec3 irA; vec3 irB;
#ifdef BAKELM
irA=texture2D(lmA,vBakeUV).rgb; irB=texture2D(lmB,vBakeUV).rgb; irA*=irA*4.; irB*=irB*4.;
#else
irA=vBake.a*vBake.a*4.*uTint.rgb; irB=vBake.rgb*vBake.rgb*4.;
#endif
irA*=1.35*pow(max(dot(irA,vec3(.33)),1e-4),-.32); irB*=2.*pow(max(dot(irB,vec3(.33)),1e-4),-.2);
float wv=smoothstep(0.,4.,uWave.w-distance(vPositionW,uWave.xyz));
vec3 gN=normalize(cross(dFdx(vPositionW),dFdy(vPositionW))); 
#ifdef CAUST
float cs=causticF(vPositionW.xz*.9+vPositionW.y*.35,uMix.z)*clamp(normalW.y*.8+.35,0.,1.)*uMix.w; irA*=.82+1.5*cs;
#endif
vec3 irr=irA*uMix.x+irB*uMix.y*wv;
float detail=clamp(1.+dot(normalW-normalize(vNormalW),vec3(.35,.8,.45))*1.1,.45,1.6); irr*=detail;
finalIrradiance=irr*surfaceAlbedo.rgb*aoOut.ambientOcclusionColor;
float lu=dot(irr,vec3(.3,.55,.15)); finalRadianceScaled*=clamp(.12+lu*1.5,0.,1.15);
#endif
`,
    };
  }
}
