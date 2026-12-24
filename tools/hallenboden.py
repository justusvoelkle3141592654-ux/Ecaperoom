"""Ersetzt die Maserung der hellen Platten im Hallenboden durch gerechnete Marmoradern. Einmalig auf floor_hall_diff.webp angewandt."""
import numpy as np, os
from PIL import Image, ImageFilter
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'public/assets/tex/floor_hall_diff.webp'); im = Image.open(P).convert('RGB'); W, H = im.size; rng = np.random.default_rng(3); N = 5200
def rausch(z): return np.asarray(Image.fromarray(rng.random((z, z)).astype(np.float32)).resize((N, N), Image.BICUBIC))
def fbm(z, o=5): return sum(rausch(z*2**k)*.5**k for k in range(o))/sum(.5**k for k in range(o))
def adern(z, br):
    a = fbm(z); u, v = (((fbm(9)-.5)*700).astype(int) for _ in 'uv'); y, x = np.mgrid[0:N, 0:N]; return np.exp(-np.abs(a[np.clip(y+u, 0, N-1), np.clip(x+v, 0, N-1)]-.5)/br)
g = (1+.22*(fbm(7)-.5)-.34*adern(6, .007)*np.clip(fbm(9)*2.6-.8, 0, 1)-.13*adern(14, .005)-.06*adern(30, .01))[600:600+H, 600:600+W, None]
a = np.asarray(im).astype(np.float32); glatt = np.asarray(im.filter(ImageFilter.MedianFilter(21)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32); hell = a.mean(2); gm = glatt.mean(2)
dunkel = np.asarray(Image.fromarray(((hell < 78) | (np.ptp(a, axis=2) > 75)).astype(np.uint8)*255).filter(ImageFilter.MaxFilter(7))) > 0
m = ((gm > 118) & (np.ptp(glatt, axis=2) < 60) & ~dunkel).astype(np.uint8)*255; m = np.asarray(Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32)[..., None]/255
y, x = np.mgrid[0:H, 0:W]; raster = (np.abs((x-224+80) % 160-80) < 4) | (np.abs((y-160+80) % 160-80) < 4); fug = np.where(raster & (hell < gm-14), hell/np.maximum(gm, 1), 1)[..., None]   # vorhandene Plattenfugen bleiben stehen
b = a*(1-m)+m*np.maximum(glatt, 120)*g*fug; Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).save(P, quality=88, method=5)
