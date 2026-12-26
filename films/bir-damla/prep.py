"""Ürün fotoğraflarından 3D dokuları hazırlar: düzleştirilmiş etiket ve tüp silueti."""
import json, pathlib, numpy as np
from PIL import Image
A = pathlib.Path(__file__).resolve().parents[2] / "outputs/bevira/assets"
im = Image.open(A/"rose.png").convert("RGB")
q = [(292,522),(93,1437),(488,1540),(700,608)]          # sol üst, sol alt, sağ alt, sağ üst (2x kırpıntı)
q = [v for x, y in q for v in (330+x/2, 90+y/2)]
im.transform((860, 1960), Image.QUAD, q, Image.BICUBIC).save(A/"label.png")
t = Image.open(A/"jeju1.jpg").convert("RGB"); a = np.asarray(t).astype(int)
m = (a.min(2) < 246); ys = np.where(m.sum(1) > 40)[0]; y0, y1 = ys[0], ys[-1]
prof = []
for y in np.linspace(y0+1, y1-1, 60).astype(int):
    xs = np.where(m[y])[0]; prof.append([float(1-y/1000), float(xs[0]/1000), float(xs[-1]/1000)])
json.dump(prof, open(A/"tube.json", "w")); print(y0, y1, prof[0], prof[45], prof[-1])
