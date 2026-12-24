"""Mischt die beiden gerechneten Umgebungen (A Meereslicht, B Lampen) zu den Spiegelbildern des Spiels: env0 Notlicht, env1 volles Licht."""
import numpy as np, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASIS = .42
def lies(p):
    b = open(p, 'rb').read(); i = b.index(b'\n\n')+2; j = b.index(b'\n', i); s = b[i:j].split(); h, w = int(s[1]), int(s[3]); o = j+1; out = np.zeros((h, w, 4), np.uint8); a = np.frombuffer(b, np.uint8)
    for y in range(h):
        o += 4
        for c in range(4):
            x = 0
            while x < w:
                n = int(a[o]); o += 1
                if n > 128: out[y, x:x+n-128, c] = a[o]; o += 1; x += n-128
                else: out[y, x:x+n, c] = a[o:o+n]; o += n; x += n
    e = out[..., 3:].astype(float); return out[..., :3]*np.where(e > 0, 2.0**(e-136), 0)
def schreib(p, v):
    h, w = v.shape[:2]; m = v.max(2); e = np.where(m > 1e-9, np.floor(np.log2(np.maximum(m, 1e-9)))+1, -128); q = np.zeros((h, w, 4), np.uint8); q[..., :3] = np.clip(v/(2.0**e)[..., None]*256, 0, 255); q[..., 3] = np.where(m > 1e-9, e+128, 0)
    with open(p, 'wb') as f:
        f.write(b'#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n' % (h, w))
        for y in range(h):
            f.write(bytes([2, 2, w >> 8, w & 255]))
            for c in range(4):
                for x in range(0, w, 128): t = q[y, x:x+128, c]; f.write(bytes([len(t)])+t.tobytes())
for l in range(1, 6):
    a, b = (lies(f'{R}/tools/blender/env/level{l}{k}.hdr') for k in 'AB'); b = np.minimum(b, 40)
    for i, k in enumerate((BASIS, 1)): schreib(f'{R}/public/assets/level{l}/env{i}.hdr', a+b*k)
    assert abs(lies(f'{R}/public/assets/level{l}/env1.hdr')-(a+b)).max() < .4
print('fertig')
