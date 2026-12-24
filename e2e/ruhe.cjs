// Prüft, ob die Kamera in jeder Nahansicht still steht. Aufruf: node e2e/ruhe.cjs  (URL=… für einen anderen Server)
const { chromium } = require('playwright'); (async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); let schlecht = 0;
  for (let n = 1; n <= 5; n++) {
    const p = await b.newPage({ viewport: { width: 480, height: 300 } }); await p.addInitScript(() => localStorage.setItem('abyssia.settings', JSON.stringify({ tier: 0, autoRes: false, autoTier: false, reduceMotion: true }))); await p.goto(process.env.URL || 'http://localhost:8927/'); await p.waitForSelector('.menu'); await p.evaluate(n => { window.__abyssia.start({ seed: 5, level: n }); }, n); await p.waitForFunction(() => window.__abyssia.game?.running, null, { timeout: 90000, polling: 400 });
    const r = await p.evaluate(async () => { const g = window.__abyssia.game, P = g.world.player, bild = () => new Promise(r => requestAnimationFrame(r)), out = []; for (const v of g.world.info.views) { P.focus(v); do await bild(); while (P.busy); await bild(); const a = P.cam.position.clone(); for (let i = 0; i < 10; i++) P.update(.016); out.push([v.id, a.subtract(P.cam.position).length(), P.forward().subtract(P.cam.getForwardRay().direction).length()]); } return out; });
    const x = r.filter(q => q[1] > 1e-6 || q[2] > .002); schlecht += x.length; console.log(x.length ? 'FEHLER' : 'ok', 'Level', n, r.length, 'Ansichten', JSON.stringify(x)); await p.close();
  }
  await b.close(); process.exit(schlecht ? 1 : 0);
})();
