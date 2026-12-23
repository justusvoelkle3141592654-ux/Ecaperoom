import { defineConfig } from 'vite'; import { VitePWA } from 'vite-plugin-pwa';
export default defineConfig({
  base: './', build: { target: 'es2022', chunkSizeWarningLimit: 6000, assetsInlineLimit: 0 }, optimizeDeps: { exclude: ['@babylonjs/havok'] }, server: { proxy: { '/ws': { target: 'ws://127.0.0.1:8927', ws: true } } },
  plugins: [VitePWA({ registerType: 'prompt', injectRegister: false, manifest: { name: 'Abyssia – Das Erwachen der Tiefe', short_name: 'Abyssia', lang: 'de', display: 'fullscreen', orientation: 'any', background_color: '#04141a', theme_color: '#04141a', start_url: './', icons: [{ src: 'icon-192.png', sizes: '192x192', type: 'image/png' }, { src: 'icon-512.png', sizes: '512x512', type: 'image/png', purpose: 'any maskable' }] },
    workbox: { globPatterns: ['**/*.{js,css,html,woff2,wasm,svg}'], maximumFileSizeToCacheInBytes: 12e6, navigateFallback: 'index.html', runtimeCaching: [{ urlPattern: ({ url }) => /\/assets\/.*\.(webp|glb|hdr|json|mp3)$/.test(url.pathname), handler: 'StaleWhileRevalidate', options: { cacheName: 'spieldaten' } }] } })],
});
