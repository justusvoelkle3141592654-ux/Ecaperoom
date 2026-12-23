"""Entrauscht Lightmaps (OpenImageDenoise), kodiert sie als sqrt(v/4) in WebP und packt das GLB."""
import sys, os, ctypes, glob, numpy as np, subprocess
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def lib(pat):
    for p in sys.path:
        for f in sorted(glob.glob(os.path.join(p, pat), recursive=True)): return f
def denoise(a):
    try:
        t = lib('**/libtbb.so.12*'); t and ctypes.CDLL(t, mode=ctypes.RTLD_GLOBAL)
        import oidn
        d = oidn.NewDevice(); oidn.CommitDevice(d); f = oidn.NewFilter(d, 'RTLightmap'); r = np.zeros_like(a)
        oidn.SetSharedFilterImage(f, 'color', a, oidn.FORMAT_FLOAT3, a.shape[1], a.shape[0]); oidn.SetSharedFilterImage(f, 'output', r, oidn.FORMAT_FLOAT3, a.shape[1], a.shape[0])
        oidn.CommitFilter(f); oidn.ExecuteFilter(f); print('entrauscht', a.mean(), r.mean()); return r if r.mean() > 0 else a
    except Exception as e: print('ohne Entrauschen:', repr(e)); return a
def dilate(a, n=8):
    m = a.sum(-1) > 1e-6
    for _ in range(n):
        s = np.zeros_like(a); c = np.zeros(a.shape[:2], np.float32)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): s += np.roll(a*m[..., None], (dx, dy), (0, 1)); c += np.roll(m.astype(np.float32), (dx, dy), (0, 1))
        f = (~m) & (c > 0); a[f] = s[f]/c[f][:, None]; m |= f
    return a
name = sys.argv[1]; out = f'{ROOT}/public/assets/{name}'
for k in 'AB':
    a = np.load(f'{ROOT}/.cache/{name}/lm{k}.npy').astype(np.float32); a = np.ascontiguousarray(np.nan_to_num(a)); a = dilate(denoise(dilate(a, 4)), 4); print(k, 'Mittel', a[a.sum(-1) > 0].mean(), 'P99', np.percentile(a, 99), a.shape)
    im = Image.fromarray((np.clip(np.sqrt(np.clip(a, 0, None)/4), 0, 1)*255+.5).astype(np.uint8)[::-1]); im.save(f'{out}/lm{k}.webp', quality=88, method=4); im.resize((im.width//2,)*2, Image.LANCZOS).save(f'{out}/lm{k}_s.webp', quality=86)
