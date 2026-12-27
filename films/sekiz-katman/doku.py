"""Ürün fotoğrafını iki dokuya ayırır: yazısız taban (base) ve yazı/çizim çarpanı (ink). Yazı yeniden yazılmaz."""
import numpy as np, cv2, pathlib
O = pathlib.Path(__file__).resolve().parents[2]/"outputs/bevira/sekiz/tex"
a = cv2.imread(str(O/"ecobe-hyaluronic-acid-boosting-ampoule_1.png")).astype("f4")/255; K = 4
x0, x1, y0, y1 = 334, 666, 418, 898                                  # gövde
b = a[y0:y1, x0:x1].copy(); H, W = b.shape[:2]; Y0, Y1 = 464-y0, 836-y0
r = b[Y0:Y1]; c = cv2.morphologyEx(cv2.copyMakeBorder(cv2.GaussianBlur(r, (0, 0), .8), 40, 40, 40, 40, cv2.BORDER_REFLECT), cv2.MORPH_CLOSE, np.ones((33, 33)))
c = cv2.GaussianBlur(c, (0, 0), 7)[40:-40, 40:-40]; m = np.zeros((H, W), "f4"); m[Y0+6:Y1-6, 20:-10] = 1; m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]
base = b.copy(); full = b.copy(); full[Y0:Y1] = c; base = b*(1-m)+full*m
q = np.clip(b/np.maximum(full, .05), 0, 1); q = 1-np.clip((1-q-.055)/.945, 0, 1); q = 1-(1-q)*m
up = lambda i, k: cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
q = up(q, K); q = cv2.GaussianBlur(q, (0, 0), 1.6); q = np.clip(q+1.1*(q-cv2.GaussianBlur(q, (0, 0), 4)), 0, 1); base = np.clip(up(base, 2), 0, 1)
for n, i in (("base", base), ("ink", q)):
    i = i[..., ::-1].astype("f4"); open(O/f"{n}.f32", "wb").write(np.array(i.shape[1::-1], "i4").tobytes()+i.tobytes())
    cv2.imwrite(str(O/f"{n}.png"), (i[..., ::-1]*255).astype("u1")); print(n, i.shape)
z = up(base, 2)[:q.shape[0], :q.shape[1]]*q; cv2.imwrite(str(O/"kontrol.png"), (np.hstack([up(b, K), z])*255).clip(0, 255).astype("u1"))
