"""Mittlere Farbe jeder Kacheltextur und Zielfarbe aus Blender: damit wirken Oberflächen im Spiel wie beim Lichtbacken."""
import json,re,glob,os,numpy as np; from PIL import Image
src=open('tools/blender/lib.py').read(); M=eval('{'+re.search(r"MATS = \{(.*?)\n\}",src,re.S).group(1)+'}'); avg={}
for f in glob.glob('public/assets/tex/*_diff.webp'):
    a=np.asarray(Image.open(f).convert('RGB').resize((64,64)),float)/255; avg[os.path.basename(f)[:-10]]=[round(float(v),4) for v in (a**2.2).reshape(-1,3).mean(0)]
json.dump({'avg':avg,'ziel':{k:v[0] for k,v in M.items()}},open('src/engine/farben.json','w'),separators=(',',':'))
