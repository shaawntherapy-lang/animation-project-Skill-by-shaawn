"""Sitedeki fotoğrafta "Yağlı Cilt Suyu" yazıyor; gerçek şişede (markanın kendi reel'i) "Yağlı Gül Suyu".
Kelimeyi etiketin kendi harflerinden kurar: C+çubuk -> G, "Suyu"daki u + i'nin noktaları -> ü, l aynen kalır."""
import pathlib, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom
A = pathlib.Path(__file__).resolve().parents[2]/"outputs/bevira/assets"
a = np.asarray(Image.open(A/"label_foto.png").convert("RGB"), "f")/255; H, W = a.shape[:2]
red = np.clip((a[..., 0]-a[..., 1]-.12)/.42, 0, 1); INK = np.median(a[890:900, 442:460][red[890:900, 442:460] > .9], 0)
def cut(x0, x1, y0=838, y1=930): return red[y0:y1, x0:x1].copy()
Y0, Y1, X0, X1 = 838, 930, 341, 512
C, u, l = cut(345, 411), cut(583, 641), cut(438, 463); dot = red[842:863, 411:435].copy()
G = np.zeros((92, 72)); G[:, :66] = C                                      # C -> G
G[42:53, 38:65] = 1; G[42:80, 53:65] = np.maximum(G[42:80, 53:65], 1); G = np.where(True, gaussian_filter(G, .7), G)
U = u.copy(); U[:24] = 0
for x in (6, 30): U[2:2+dot.shape[0], x:x+dot.shape[1]] = np.maximum(U[2:2+dot.shape[0], x:x+dot.shape[1]], dot)
m = np.zeros((92, X1-X0)); x = 2
for g, gap in ((G, 5), (U, 3), (l, 0)): m[:, x:x+g.shape[1]] = np.maximum(m[:, x:x+g.shape[1]], g); x += g.shape[1]+gap
# kâğıdı onar: yazısız piksellerden düşük frekans + komşu bölgenin dokusu
box = np.zeros((H, W)); box[Y0:Y1, X0:X1] = 1; free = ((red < .03) & (gaussian_filter(red, 3) < .03) & (box < 1)).astype("f"); n = gaussian_filter(free, 22)+1e-6
low = np.stack([gaussian_filter(a[..., c]*free, 22)/n for c in range(3)], -1)
hp = a-np.stack([gaussian_filter(a[..., c], 6) for c in range(3)], -1); t = hp[1112:1158, X0:X1]; tex = np.concatenate([t, t[::-1]], 0)
out = a.copy(); bg = np.clip(low[Y0:Y1, X0:X1]+tex*(gaussian_filter(red[1112:1158, X0:X1], 2).max() < .3), 0, 1)
e = np.minimum.reduce([np.arange(X1-X0)[None]/6+0*m, (X1-X0-1-np.arange(X1-X0))[None]/6+0*m, np.arange(92)[:, None]/6+0*m, (91-np.arange(92))[:, None]/6+0*m]).clip(0, 1)[..., None]
bg = out[Y0:Y1, X0:X1]*(1-e)+bg*e; out[Y0:Y1, X0:X1] = bg*(1-m[..., None])+INK*m[..., None]
Image.fromarray((out.clip(0, 1)*255+.5).astype("u1")).save(A/"label.png")
