// Baut ABYSSIA.zip: Spiel, Server, Windows-Laufzeit, Anleitung.  node tools/paket.mjs   (vorher npm run build)
import { cpSync, rmSync, mkdirSync, existsSync, readdirSync, writeFileSync, readFileSync, statSync } from 'node:fs'; import { execFileSync } from 'node:child_process';
const o = '.cache/paket/ABYSSIA'; rmSync('.cache/paket', { recursive: true, force: true }); mkdirSync(o + '/laufzeit', { recursive: true }); cpSync('dist', o + '/spiel', { recursive: true, filter: f => !/dist\/data/.test(f) });
mkdirSync('.cache/node', { recursive: true }); let t = readdirSync('.cache/node').find(f => /^node-win-x64-22.*\.tgz$/.test(f)); if (!t) { execFileSync('npm', ['pack', 'node-win-x64@22'], { cwd: '.cache/node' }); t = readdirSync('.cache/node').find(f => f.endsWith('.tgz')); }
execFileSync('tar', ['xzf', '.cache/node/' + t, '-C', '.cache/node']); cpSync('.cache/node/package/bin/node.exe', o + '/laufzeit/node.exe'); cpSync('tools/paket/NODE-LICENSE', o + '/laufzeit/LICENSE');
for (const f of ['ABYSSIA starten.bat', 'abyssia-starten.sh']) cpSync('tools/paket/' + f, o + '/' + f); const md = (a, b) => writeFileSync(`${o}/${b}`, readFileSync('docs/' + a, 'utf8').replace(/<!--.*?-->\n/g, '').replace(/\*\*/g, '').replace(/`/g, '').replace(/^\|[-|]+\|$/gm, '').replace(/^\| ?/gm, '  ').replace(/ ?\|$/gm, '').replace(/^#+ /gm, '').replace(/\n/g, '\r\n'));
md('ANLEITUNG.md', 'ANLEITUNG.txt'); md('PUZZLE_SOLUTIONS.md', 'KOMPLETTLÖSUNG (Vorsicht, verrät alles).txt'); md('LIZENZEN.md', 'LIZENZEN.txt'); md('ONLINE_VEROEFFENTLICHEN.md', 'IM INTERNET ANBIETEN.txt');
rmSync('ABYSSIA.zip', { force: true }); execFileSync('python3', ['-c', `import zipfile,os
z=zipfile.ZipFile('ABYSSIA.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6)
for d,_,fs in os.walk('.cache/paket/ABYSSIA'):
  for f in fs:
    p=os.path.join(d,f); z.write(p,os.path.relpath(p,'.cache/paket'), zipfile.ZIP_STORED if f.endswith(('.mp3','.webp','.glb')) else zipfile.ZIP_DEFLATED)
z.close()`]); console.log('ABYSSIA.zip', (statSync('ABYSSIA.zip').size / 1048576).toFixed(1), 'MB');
