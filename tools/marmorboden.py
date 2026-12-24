"""Baut einen polierten Art-déco-Marmorboden (Farbe, AO/Rauheit/Metall, Relief) mit gerechneten Adern."""
import numpy as np, os
from PIL import Image, ImageFilter
T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'public/assets/tex/'); N = 2048; K = 4; S = N//K; rng = np.random.default_rng(7)
def rausch(z, n=N):      # nahtloses weiches Rauschen
    a = rng.random((z, z)).astype(np.float32); return np.asarray(Image.fromarray(np.tile(a, (3, 3))).resize((3*n, 3*n), Image.BICUBIC))[n:2*n, n:2*n]
def fbm(z, o=5): return sum(rausch(z*2**k)*.5**k for k in range(o))/sum(.5**k for k in range(o))
def adern(z, br, wz=5, wv=.22):   # gewundene Adern: Nulldurchgänge eines verzerrten Rauschens
    a = fbm(z, 5); u, v = ((fbm(wz, 5)-.5)*N*wv).astype(int), ((fbm(wz, 5)-.5)*N*wv).astype(int); yy, xx = np.mgrid[0:N, 0:N]; b = a[(yy+u) % N, (xx+v) % N]; return np.exp(-np.abs(b-.5)/br)
g = .60+.30*(fbm(4)-.5)+.10*(fbm(24, 4)-.5)-.30*adern(3, .009)*np.clip(fbm(5)*2.6-.8, 0, 1)-.13*adern(7, .006)-.07*adern(14, .012); g = np.clip(g, 0, 1)[..., None]
out = np.zeros((N, N, 3), np.float32); rough = np.zeros((N, N), np.float32); metal = np.zeros((N, N), np.float32); h = np.ones((N, N), np.float32)
hell = [np.array([.80, .77, .70]), np.array([.74, .72, .67])]; dunkel = np.array([.10, .17, .17])
for i in range(K):
    for j in range(K):
        a, b = rng.integers(0, N-S, 2); p = np.rot90(g[a:a+S, b:b+S], rng.integers(4)); out[i*S:(i+1)*S, j*S:(j+1)*S] = hell[(i+j) % 2]*(.50+.86*p)*rng.uniform(.96, 1.03); rough[i*S:(i+1)*S, j*S:(j+1)*S] = rng.uniform(.42, .5)+.12*(1-p[..., 0])
y, x = np.mgrid[0:N, 0:N]; dx = np.abs((x+S/2) % S-S/2); dy = np.abs((y+S/2) % S-S/2); d = dx+dy; fuge = (np.minimum(dx, dy) < 3.2); raute = d < 92; ring = (d >= 92) & (d < 102)
out[raute] = (dunkel*(1.9-1.5*np.roll(g, 311, 1)))[raute]; rough[raute] = .36; f = fuge & ~raute & ~ring; out[f] = [.30, .27, .22]; rough[f] = .85; h[f] = .0; out[ring] = [.70, .50, .24]; metal[ring] = 1; rough[ring] = .5; h[ring] = .7
h = np.asarray(Image.fromarray((h*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.4))).astype(np.float32)/255; gx = np.roll(h, -1, 1)-np.roll(h, 1, 1); gy = np.roll(h, -1, 0)-np.roll(h, 1, 0); n = np.stack([-gx*1.4, gy*1.4, np.ones_like(h)], 2); n /= np.linalg.norm(n, axis=2, keepdims=True)
sv = lambda a, k, q=88: Image.fromarray((np.clip(a, 0, 1)*255+.5).astype(np.uint8)).save(T+f'marmorboden_{k}.webp', quality=q, method=5)
sv(out, 'diff'); sv(np.stack([.75+.25*h, rough, metal], 2), 'arm'); sv(n*.5+.5, 'nor', 90); lin = np.where(out <= .04045, out/12.92, ((out+.055)/1.055)**2.4); print([round(float(v), 4) for v in lin.reshape(-1, 3).mean(0)])
