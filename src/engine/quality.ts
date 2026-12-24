import type { AbstractEngine } from '@babylonjs/core';
export type Tier = 0 | 1 | 2 | 3 | 4;
export const TIERS = ['Energiesparend', 'Niedrig', 'Mittel', 'Hoch', 'Ultra'];
export interface Q { scale: number; normals: boolean; aniso: number; caustics: boolean; clearcoat: boolean; small: boolean; lite: boolean; post: boolean; ssao: boolean; spiegel: number; msaa: number; fish: number; dust: number; rays: boolean; shadow: number; env: number; far: number; fps: number }
export const QUALITY: Q[] = [
  { scale: .6, normals: false, aniso: 1, caustics: false, clearcoat: false, small: true, lite: true, post: false, ssao: false, spiegel: 0, msaa: 1, fish: 60, dust: 0, rays: false, shadow: 0, env: 64, far: 160, fps: 30 },
  { scale: .8, normals: false, aniso: 2, caustics: false, clearcoat: false, small: true, lite: true, post: true, ssao: false, spiegel: 0, msaa: 1, fish: 120, dust: 120, rays: true, shadow: 0, env: 128, far: 200, fps: 40 },
  { scale: 1, normals: true, aniso: 4, caustics: true, clearcoat: false, small: true, lite: true, post: true, ssao: false, spiegel: 0, msaa: 2, fish: 260, dust: 260, rays: true, shadow: 512, env: 128, far: 260, fps: 55 },
  { scale: 1.25, normals: true, aniso: 8, caustics: true, clearcoat: true, small: false, lite: false, post: true, ssao: true, spiegel: 640, msaa: 4, fish: 500, dust: 420, rays: true, shadow: 1024, env: 256, far: 320, fps: 55 },
  { scale: 2, normals: true, aniso: 16, caustics: true, clearcoat: true, small: false, lite: false, post: true, ssao: true, spiegel: 1080, msaa: 4, fish: 900, dust: 700, rays: true, shadow: 2048, env: 256, far: 400, fps: 55 },
];
/** Kurzer Leistungstest: füllt den Bildschirm mit einem teuren Shader und misst echte GPU-Dauer über readPixels. */
export function benchmark(): Tier {
  const mobile = matchMedia('(pointer: coarse)').matches; const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('webgl2'); if (!g) return 0;
  const info = g.getExtension('WEBGL_debug_renderer_info'); const name = info ? String(g.getParameter(info.UNMASKED_RENDERER_WEBGL)) : ''; const sh = (t: number, s: string) => { const x = g.createShader(t)!; g.shaderSource(x, s); g.compileShader(x); return x; };
  const p = g.createProgram()!; g.attachShader(p, sh(g.VERTEX_SHADER, '#version 300 es\nvoid main(){vec2 v=vec2(gl_VertexID%2,gl_VertexID/2)*4.-1.;gl_Position=vec4(v,0,1);}')); g.attachShader(p, sh(g.FRAGMENT_SHADER, '#version 300 es\nprecision highp float;out vec4 o;void main(){vec2 p=gl_FragCoord.xy*.01;float a=0.;for(int i=0;i<160;i++){p=vec2(sin(p.y*1.3+a),cos(p.x*1.1-a));a+=p.x*p.y;}o=vec4(a);}'));
  g.linkProgram(p); g.useProgram(p); const px = new Uint8Array(4); const once = () => { g.drawArrays(g.TRIANGLES, 0, 3); g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px); }; once(); once(); const t0 = performance.now(); let n = 0; while (performance.now() - t0 < 120) { once(); n++; } const ms = (performance.now() - t0) / n;
  g.getExtension('WEBGL_lose_context')?.loseContext(); const mem = (navigator as any).deviceMemory ?? 8, maxT = 8192;
  let t: Tier = ms < 1.2 ? 4 : ms < 3 ? 3 : ms < 7 ? 2 : ms < 16 ? 1 : 0; if (mobile && t > 2) t = 2; if (mem <= 4 && t > 1) t = 1; if (/swiftshader|llvmpipe|software/i.test(name)) t = 0; void maxT; return t;
}
/** Dynamische Auflösung: hält die Zielbildrate, indem die interne Auflösung langsam nachgeführt wird. */
export class DynRes {
  private acc = 0; private n = 0; k = 1; onDrop?: () => void; private low = 0;
  constructor(private e: AbstractEngine, public q: Q, public auto = true) { this.apply(); }
  apply() { const dpr = Math.min(window.devicePixelRatio || 1, this.q.scale); const s = Math.min(dpr, this.q.scale) * this.k; this.e.setHardwareScalingLevel(1 / Math.max(.35, s)); }
  frame(ms: number) { if (!this.auto || document.hidden || ms > 500) return; this.acc += ms; this.n++; if (this.acc < 2000) return; const fps = 1000 * this.n / this.acc; this.acc = 0; this.n = 0; const old = this.k; if (fps < this.q.fps * .82) this.k = Math.max(.5, this.k - .1); else if (fps > this.q.fps * .98 && this.k < 1) this.k = Math.min(1, this.k + .05); if (this.k !== old) this.apply(); if (this.k <= .5 && fps < this.q.fps * .6) { if (++this.low > 6) { this.low = 0; this.onDrop?.(); } } else this.low = 0; }
}
