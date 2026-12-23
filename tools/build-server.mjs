import { build } from 'esbuild';
await build({ entryPoints: ['server/main.ts'], bundle: true, platform: 'node', format: 'esm', target: 'node20', outfile: 'dist/server.mjs', external: ['bufferutil', 'utf-8-validate'], banner: { js: "import{createRequire as __cr}from'node:module';const require=__cr(import.meta.url);" }, legalComments: 'none' });
console.log('dist/server.mjs gebaut');
