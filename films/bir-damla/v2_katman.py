"""v2 Isparta sahnesinin katmanlarını Blender için dışa aktarır -> outputs/bevira/kamera-arkasi/v2tex"""
import numpy as np, cv2, film2 as f
O = f.B/"kamera-arkasi/v2tex"; O.mkdir(parents=True, exist_ok=True)
def w(n, a): cv2.imwrite(str(O/f"{n}.png"), (np.clip(a, 0, 1)*255).astype("u1"))
D, yh, _ = f.scene("isp"); np.savez(O/"d.npz", D=D, yh=yh); w("tarla", f.rd(f.I/"isp_bos_x.png"))
for i in range(2): w(f"kids{i}", f.cells("kids")[i]); w(f"kiz{i}", f.cells("kiz")[i])
for i, c in enumerate(f.cells("kus")): c = c.copy(); c[..., :3] = c[..., :3]*.22+.05; w(f"kus{i}", c)
for i, c in enumerate(f.cells("yaprak")): w(f"yaprak{i}", c)
b = f.key(f.rd(f.I/"fg_gul_x.png")); b = b[int(b.shape[0]*.44):]; w("gul", b)
print(D.shape, yh, D.max(), b.shape, [c.shape for c in f.cells("kids")[:2]+f.cells("kiz")[:2]+f.cells("kus")])
