"""Bir Damla v2: Google görselleri + derinlikli kamera, akışla hareket eden insanlar, kuşlar, çocuklar, yazılar.
film2.py <çıktı.mp4> <ses.wav> [fps] | film2.py --kare 10,200,... <önek>      (görseller: outputs/bevira/v2/img)"""
import sys, pathlib, subprocess, numpy as np, cv2
from functools import lru_cache
sys.path.insert(0, str(pathlib.Path(__file__).parent)); cv2.setNumThreads(1)
B = pathlib.Path(__file__).resolve().parents[2]/"outputs/bevira"; I = B/"v2/img"; W, H, FPS, TOT = 1080, 1920, 24, 614
w, h, S, F, CX, CY = 756, 1344, 1080/756, 1075., 378., 672.
def ez(a, b, x): t = min(1., max(0., (x-a)/(b-a))); return t*t*(3-2*t)
def rd(p): return cv2.imread(str(p)).astype("f4")/255
def fit(im, s): return cv2.resize(im, (int(w*s), int(h*s)), interpolation=cv2.INTER_AREA)
@lru_cache(None)
def pyr(n): a = rd(I/f"{n}_x.png"); m = a.shape[1]/w; return {s: (a if s == m else fit(a, s)) for s in ([1.4286, 2., 2.8, 4.] if m > 3 else [1.4286, 2.])}
def key(im):
    """Mavi perde: alfa + mavi sızıntısını temizle."""
    b, g, r = cv2.split(im); k = b-np.maximum(g, r); a = np.clip(1-(k-.12)/.45, 0, 1); a = cv2.erode(a, np.ones((3, 3), "u1")); a = cv2.GaussianBlur(a, (0, 0), .7)
    b = np.minimum(b, np.maximum(g, r)*.96); return np.dstack([b, g, r, a])
@lru_cache(None)
def cells(n):
    a = key(rd(I/f"{n}_x.png")); ch, cw = a.shape[0]//3, a.shape[1]//2; out = []
    for i in range(6):
        c = a[i//2*ch:(i//2+1)*ch, i%2*cw:(i%2+1)*cw]; ys, xs = np.where(c[..., 3] > .3); out.append(c[max(0, ys.min()-3):ys.max()+4, max(0, xs.min()-3):xs.max()+4])
    return out
@lru_cache(None)
def bush(n, sc, bl, flip): a = key(rd(I/f"{n}_x.png")); a = a[int(a.shape[0]*.44):]; a = a[:, ::-1] if flip else a; a = cv2.resize(a, (int(1080*sc), int(1080*sc*a.shape[0]/a.shape[1])), interpolation=cv2.INTER_AREA); p = a.copy(); p[..., :3] *= p[..., 3:]; return cv2.GaussianBlur(p, (0, 0), bl)
def put(img, spr, x, y, mul=1., pre=False):
    """spr'yi sol üst (x,y) alt piksel konumuna yerleştirir."""
    x0, y0 = int(np.floor(x)), int(np.floor(y)); sh, sw = spr.shape[:2]; m = np.float32([[1, 0, x-x0], [0, 1, y-y0]]); p = spr.copy()
    if not pre: p[..., :3] *= p[..., 3:]
    p = cv2.warpAffine(p, m, (sw+1, sh+1)); a, b, c, d = max(0, x0), max(0, y0), min(W, x0+sw+1), min(H, y0+sh+1)
    if c <= a or d <= b: return
    q = p[b-y0:d-y0, a-x0:c-x0]*mul; r = img[b:d, a:c]; r[:] = r*(1-q[..., 3:])+q[..., :3]
PEOPLE = {"isp": [(461, 960, 120), (326, 945, 100), (182, 880, 100), (148, 785, 70), (241, 758, 70), (362, 758, 70), (418, 708, 55), (124, 686, 45), (262, 652, 45), (295, 652, 45), (376, 655, 45), (644, 621, 40)],
          "jej": [(378, 890, 80), (490, 905, 80), (576, 875, 75), (446, 810, 60), (504, 762, 55), (621, 800, 60), (646, 838, 65)]}
@lru_cache(None)
def scene(k):
    a, b, yh = {"isp": ("isp_bos", "isp_p2", 500), "jej": ("jeju_bos", "jej_p2", 493)}[k]
    d = cv2.resize(np.load(I/f"{a}_d.npy").astype("f4"), (w, h)); g = np.arange(h)[:, None]*np.ones((1, w)); m = (g > yh+80) & (d > .05) & (d < .97)
    A = np.stack([d[m], np.ones(m.sum())], 1); c = np.linalg.lstsq(A, (g[m]-yh)/F, rcond=None)[0]; D = np.clip(d*c[0]+c[1], 0, None)*np.clip((g-yh+25)/60, 0, 1); D = cv2.GaussianBlur(cv2.dilate(D.astype("f4"), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))), (0, 0), 4.5)
    ga, gb = (cv2.cvtColor((fit(rd(I/f"{q}.jpg"), 1)*255).astype("u1"), cv2.COLOR_BGR2GRAY) for q in (a, b)); fl = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(ga, gb, None); fl = cv2.GaussianBlur(fl, (0, 0), 2.5)
    Y, X = np.mgrid[:h, :w].astype("f4"); R = []
    for x, y, r in PEOPLE[k]:
        body = np.exp(-(((X-x)/(r*.42))**2+((Y-(y-r*.18))/(r*.5))**2)**1.5); up = np.clip((y+r*.35-Y)/(r*.9), 0, 1.3); R.append((body[..., None]*fl, body*up*r))
    return D, yh, R
def moves(k, t):
    dx = np.zeros((h, w), "f4"); dy = dx.copy(); D, yh, R = scene(k)
    for i, (f, b) in enumerate(R):
        q = .5-.5*np.cos(t*(2.3+.25*(i%4))+i*1.7); q = q*1.5+.25*np.sin(t*5.1+i); sw = .030*np.sin(t*(1.15+.13*(i%3))+i*2.1)
        dx -= f[..., 0]*q+b*sw; dy -= f[..., 1]*q+b*abs(sw)*.35
    Y, X = np.mgrid[:h, :w].astype("f4"); wind = np.clip(D-.12, 0, .8)*1.5; dx += wind*np.sin(X*.05+Y*.031+t*2.6)*(.6+.4*np.sin(t*.9+X*.01)); return dx, dy
class Cam:
    def __init__(s, tx=0, ty=0, tz=0, zoom=1, px=0, py=0): s.v = tuple(map(float, (tx, ty, tz, zoom, px, py)))
    def fwd(s, x, y, D):
        tx, ty, tz, z, px, py = s.v; q = 1-tz*D; X = ((x-CX)-F*tx*D)/q; Y = ((y-CY)+F*ty*D)/q; return ((X*z+px)*S+W/2, (Y*z+py)*S+H/2, z*S/q)
    def inv(s, D):
        tx, ty, tz, z, px, py = s.v; gx, gy = np.meshgrid((np.arange(270)*4+1.5-W/2)/S, (np.arange(480)*4+1.5-H/2)/S); X = ((gx-px)/z).astype("f4"); Y = ((gy-py)/z).astype("f4"); x, y = X+CX, Y+CY
        d = cv2.remap(cv2.dilate(D, np.ones((71, 31), "u1")), x, y, 1, borderMode=cv2.BORDER_REPLICATE)      # yakın yüzeyden başla: öndeki insan arkadakini örtsün
        if ty < 0: x, y = (CX+X*(1-tz*d)+F*tx*d).astype("f4"), (CY+Y*(1-tz*d)-F*ty*d).astype("f4")
        for _ in range(40): d = cv2.remap(D, x, y, 1, borderMode=cv2.BORDER_REPLICATE); q = 1-tz*d; x = .75*x+.25*(CX+X*q+F*tx*d); y = .75*y+.25*(CY+Y*q-F*ty*d); x, y = x.astype("f4"), y.astype("f4")
        return big(x), big(y)
def big(a): M = np.float32([[4, 0, 1.5], [0, 4, 1.5]]); return cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def tex(n, x, y, zoom):
    P = pyr(n); s = next((q for q in sorted(P) if q >= zoom*S*.93), max(P)); return cv2.remap(P[s], (x+.5)*s-.5, (y+.5)*s-.5, cv2.INTER_LINEAR if zoom*S < s*1.02 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def kid(img, cam, yh, who, x, y, hr, t, ph, tint, hue, shv, sha):
    c = cells(who); i = int(t*9+ph) % 4; s = c[[0, 1, 0, 1][i]]; s = s[:, ::-1] if i > 1 else s; s = s.copy();
    if who == "kiz" and hue is not None: e = np.clip((s[..., 2]-s[..., 0]-.32)/.15, 0, 1)*(np.arange(len(s)) > len(s)*.2)[:, None]*(np.arange(len(s)) < len(s)*.6)[:, None]; e = e[..., None].astype("f4"); s[..., :3] = s[..., :3]*(1-e)+(s[..., :3].max(-1, keepdims=True)*np.float32(hue))*e; hue = None
    X, Y, z = cam.fwd(x, y, (y-yh)/F); ht = hr*(y-yh)*z
    if hue is not None:
        top = np.zeros(s.shape[:2], "f4"); top[int(len(s)*.2):int(len(s)*.52)] = 1; l = s[..., :3].mean(-1); m = top*(l > .5)*(np.ptp(s[..., :3], -1) < .14); m = cv2.GaussianBlur(m, (0, 0), 1)[..., None]; s[..., :3] = s[..., :3]*(1-m)+l[..., None]*np.float32(hue)*m
    k = ht/s.shape[0]; s = cv2.resize(s, (max(2, int(s.shape[1]*k)), max(2, int(ht))), interpolation=cv2.INTER_AREA); s[..., :3] *= np.float32(tint); s = np.clip(s, 0, 1); bob = abs(np.sin((t*9+ph)*np.pi/2))*ht*.03
    L = int(ht*2.4); q = np.zeros((L, L, 4), "f4"); vx, vy = shv; M = np.float32([[1, -vx, vx*ht-s.shape[1]/2+L/2], [0, -vy, vy*ht+L/3]]); q[..., 3] = cv2.GaussianBlur(cv2.warpAffine(s[..., 3], M, (L, L)), (0, 0), 2+ht*.012)*sha; q[..., :3] = np.float32([.05, .06, .09])
    put(img, q, X-L/2, Y-L/3-ht*.03); put(img, s, X-s.shape[1]/2, Y-ht-bob)
def bird(img, x, y, size, t, ph, left, tone):
    c = cells("kus"); sq = [0, 1, 2, 4, 5, 5, 4, 2, 1]; s = c[sq[int(t*13+ph*9) % 9]]; full = c[0].shape[1]; k = size/full; s = cv2.resize(s, (max(3, int(s.shape[1]*k)), max(3, int(s.shape[0]*k))), interpolation=cv2.INTER_AREA).copy()
    beak = np.argmax((s[..., 3] > .4)[:, -max(2, int(4*k)+2):].any(1)); s[..., :3] = s[..., :3]*np.float32(tone[0])+np.float32(tone[1]); wd = s.shape[1]
    if left: put(img, s[:, ::-1], x, y-beak)
    else: put(img, s, x-wd, y-beak)
def petals(img, t, seed, n, lo, hi, t0, warm, y0=-150, side=False):
    r = np.random.default_rng(seed); c = cells("yaprak")
    for i in range(n):
        x, sp, sz, p, st = r.uniform(-.1, 1.05)*W, r.uniform(210, 400), r.uniform(lo, hi), r.uniform(0, 6), t0+r.uniform(0, 2.6); q = t-st
        if q < 0: continue
        if side: x = (x*.22-60) if i % 2 else W*.86+x*.14
        s = c[i % 6]; k = sz/s.shape[1]; a = 60*np.sin(q*1.7+p)+q*r.uniform(-50, 50); m = int(sz*1.6); fl = .45+.55*abs(np.cos(q*1.9+p)); M = cv2.getRotationMatrix2D((s.shape[1]/2, s.shape[0]/2), a, k); M[1] *= fl; M[:, 2] += [m/2-s.shape[1]/2, m/2-s.shape[0]/2*fl]
        z = s.copy(); z[..., :3] *= z[..., 3:]; z = cv2.warpAffine(cv2.GaussianBlur(z, (0, 0), .5/k), M, (m, m)); z[..., :3] *= np.float32(warm); z = cv2.GaussianBlur(z, (0, 0), .8+max(0, sz-60)*.035); put(img, z, x+(25 if side else 90)*np.sin(q*1.1+p)+q*(0 if side else 40), y0+sp*q, 1, True)
def glow(img, x, y, a, col):
    Y, X = np.mgrid[:480, :270].astype("f4"); d = np.hypot(X-x/4, Y-y/4); g = a*(.55*np.exp(-(d/26)**2)+.45*np.exp(-d/85)); g = cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]*np.float32(col); return 1-(1-img)*(1-np.clip(g, 0, 1))
def isp(n):
    u = n/204; t = n/FPS; up = ez(.02, .46, u)-ez(.56, .98, u); cam = Cam(ty=-.27+.50*up, tz=.02+.33*ez(0, 1, u)*.6+.33*.4*u, zoom=1.20-.15*up, py=-48*up+20, px=10*np.sin(u*3)); D, yh, _ = scene("isp"); x, y = cam.inv(D); dx, dy = moves("isp", t)
    im = tex("isp_bos", x+cv2.remap(dx, x, y, 1), y+cv2.remap(dy, x, y, 1), 1.3); sx, sy, _ = cam.fwd(511, 372, 0); im = glow(im, sx, sy, .26+.02*np.sin(t*2), [.55, .78, 1])
    f = 1/(1/115+(1/345-1/115)*u)
    for i, (l, dl, who, hue, ph) in enumerate([(.62, -9, "kids", None, 0), (.735, 6, "kiz", None, 1.3), (.86, -3, "kids", [.42, .36, .86], 2.4)]): kid(im, cam, yh, who, 393+l*(f+dl)+3*np.sin(t*1.3+i), yh+f+dl, .32, t, ph, [.62, .74, .92], hue, (.28, .95), .42)
    r = np.random.default_rng(4)
    for i in range(9): ox, oy, sz = -abs(i-3)*95+r.uniform(-25, 25), (i-3)*38+r.uniform(-20, 20), r.uniform(62, 92); q = t-3.7; bird(im, -60+ox+q*330, sy-215+oy-q*16+14*np.sin(t*1.4+i), sz, t, r.uniform(), False, ([.20, .20, .24], [.05, .04, .05]))
    for flip, sc, y0, on in ((False, 1.42, 1180, u < .5), (True, 1.6, 1290, u >= .5)):
        yy = y0+3300*(cam.v[1]+(.27 if u < .5 else .27))
        if on and yy < H: b = bush("fg_gul", sc, 3.2, flip); put(im, b*np.float32([.80, .88, 1.0, 1]), (W-b.shape[1])/2+7*np.sin(t*1.3)-(0 if flip else 60), yy, 1, True)
    if u > .6: petals(im, t, 11, 9, 34, 95, 5.3, [.85, .9, 1])
    return im
def jej(n):
    u = n/182; t = n/FPS; dn = ez(.10, .97, u); cam = Cam(tx=.022-.03*dn, ty=.12+.10*np.sin(min(1, u/.3)*np.pi/2)-.48*dn, tz=.36*dn, zoom=1.05+.10*dn, py=-40*(1-dn)+18*dn); D, yh, _ = scene("jej"); x, y = cam.inv(D); dx, dy = moves("jej", t)
    im = tex("jeju_bos", x+cv2.remap(dx, x, y, 1), y+cv2.remap(dy, x, y, 1), 1.3); f = 1/(1/205+(1/430-1/205)*u); yy = yh+f; px = np.interp(yy, [690, 709, 763, 853, 943], [232, 240, 180, 139, 82])
    for i, (ox, dl, who, ph) in enumerate([(-.055, 0, "kiz", 0), (.075, -14, "kids", 1.4)]): kid(im, cam, yh, who, px+ox*f+4*np.sin(t*1.7+i*2), yy+dl, .235, t, ph, [.84, .93, .96], [.92, .78, .62] if who == "kiz" else [.55, .60, .95], (-.75, .22), .33)
    r = np.random.default_rng(8)
    for i in range(6): q = t-.5; bird(im, W+80+abs(i-2)*130+r.uniform(-30, 30)-q*(265+8*i), 620+(i-2)*62+r.uniform(-20, 20)+q*12+12*np.sin(t*1.5+i), r.uniform(105, 150), t*.85, r.uniform(), True, ([.93, .95, .96], [0, 0, 0]))
    b = bush("fg_cay", 1.7, 3.0, False); yb = 1130+3000*(cam.v[1]+.262)
    if yb < H: put(im, b*np.float32([.93, 1.0, .97, 1]), (W-b.shape[1])/2+8*np.sin(t*1.4), yb, 1, True)
    return im
GX, GY, GR_ = 383., 693., 128.
def gul(n):
    t = n/FPS; z = 1.02+.16*ez(0, 62, n)+5.6*max(0, (n-46)/46)**2.6; k = ez(20, 84, n); cx, cy = 378+(GX-378)*k, 672+(GY-672)*k; gx, gy = np.meshgrid((np.arange(W)+.5-W/2)/S/z, (np.arange(H)+.5-H/2)/S/z); x = (gx+cx-.5).astype("f4"); y = (gy+cy-.5).astype("f4")
    r2 = ((x-GX)/(GR_*1.15))**2+((y-GY)/(GR_*1.2))**2; m = np.exp(-r2**2); am = np.exp(-t*.5)*(1-ez(50, 80, n)); x += m*2.2*am*np.sin(t*9); y -= m*np.clip((y-(GY-GR_))/(2*GR_), 0, 1.2)*3.4*am*np.sin(t*7.3+1); sw = np.clip((GY-150-y)/500, 0, 1); x += sw*2.5*np.sin(t*1.6)
    im = tex("gul", x.astype("f4"), y.astype("f4"), z); R = np.hypot(x-GX, (y-GY)*.97)/GR_; return im, np.clip((.93-R)/.16, 0, 1)*ez(66, 80, n) if n < 88 else np.maximum(np.clip((.93-R)/.16, 0, 1), ez(87, 92, n))
KX, KY = 380., 676.
@lru_cache(None)
def cay_parts():
    a = pyr("cay_b"); out = {}; Y, X = np.mgrid[:h, :w].astype("f4"); tip = 612
    m1 = ((np.hypot((X-KX)/90, (Y-KY)/112) < 1) & (Y > 560)).astype("u1"); leaf = fit(rd(I/"cay_b.jpg"), 1); pl = leaf.copy(); half = cv2.resize(leaf, (w//4, h//4), interpolation=cv2.INTER_AREA); mh = cv2.dilate(cv2.resize(m1, (w//4, h//4)), np.ones((5, 5), "u1")); hh = half.copy()
    un = cv2.dilate(m1, np.ones((9, 9), "u1")); un[500:604, 270:450] = 1; un = cv2.resize(un, (w//4, h//4)) > 0; hh[un] = half[190:215, 60:130].mean((0, 1))
    for _ in range(4000): q = cv2.blur(hh, (3, 3)); hh[un] = q[un]                       # Laplace: kenarla kesintisiz zemin
    bg = cv2.resize(hh, (w, h), interpolation=cv2.INTER_CUBIC); s = 2.; bg = cv2.resize(bg, (int(w*s), int(h*s)), interpolation=cv2.INTER_CUBIC); T = a[2.]; q = lambda z: cv2.resize(z.astype("f4"), (int(w*s), int(h*s)))
    soft = cv2.GaussianBlur(q(m1*(Y > 585)), (0, 0), 5)[..., None]; plate = T*(1-soft)+bg*soft; body = np.clip((1-np.hypot((X-KX)/81, (Y-KY)/(103-6*np.sign(KY-Y))))*18, 0, 1); d = np.dstack([T, q(body)]); x0, x1, y0, y1 = int((KX-100)*s), int((KX+100)*s), int(555*s), int(795*s); return plate, d[y0:y1, x0:x1], (x0/s, y0/s), s
def cay(n):
    t = n/FPS; plate, d, (dx0, dy0), s = cay_parts(); T0 = 25; f = max(0, n-T0)/FPS; z = 1.13+.03*n/60; osc = -13*np.exp(-f*3.2)*np.sin(f*15) if f > 0 else 0; osc -= 9*ez(0, .3, f); osc += 5*ez(4, T0, n)
    gx, gy = np.meshgrid((np.arange(W)+.5-W/2)/S/z+CX, (np.arange(H)+.5-H/2)/S/z+CY); lw = np.exp(-(((gx-KX)/330)**2+((gy-600)/420)**2)); lw *= np.clip((760-gy)/120, 0, 1); x, y = (gx-osc*.15*lw).astype("f4"), (gy-osc*lw).astype("f4"); im = cv2.remap(plate, x*s, y*s, 1, borderMode=cv2.BORDER_REFLECT)
    def drop(sy, sx, yy, a=1):
        q = cv2.resize(d, None, fx=sx*z*S/s, fy=sy*z*S/s, interpolation=cv2.INTER_AREA); X = (KX-100*sx-CX)*z*S+W/2; put(im, q, X, (yy-CY)*z*S+H/2, a)
    if f == 0: g = ez(2, T0, n); drop(1+.10*g, 1+.03*g, dy0+osc)
    else: drop(.46+.04*np.sin(f*22)*np.exp(-f*4), .5, dy0+44*(1-.46)+osc); st = 1+.12*np.exp(-f*9)*np.cos(f*30); drop(st*.93, .93/np.sqrt(st), dy0+34+osc*0+1450*f*f+60*f)
    return im
@lru_cache(None)
def urun(): return rd(B/"v2/D_hi/D_0122.png")
def prod(n):
    a = urun(); t = n/FPS; z = (1.0+.055*(1-np.exp(-n/70)))*W/a.shape[1]; M = np.float32([[z, 0, W/2-a.shape[1]*z/2], [0, z, H*.52-a.shape[0]*z*.52]]); im = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT); X = np.linspace(0, 1, W)[None]+np.linspace(0, .45, H)[:, None]; sw = np.exp(-((X-(-.3+t*.62))/.10)**2)[..., None].astype("f4"); im = im+sw*.06*im; petals(im, t, 5, 7, 36, 74, -.5, [.95, .95, 1], side=True); return im
CUT = {"isp": 72, "jej": 268, "cay": 440, "D": 490}
@lru_cache(None)
def layers():
    import post as p; L = []; WH, GR, DK, i = p.WH, p.GR, p.DK, p.font("italic", 62, 500); s = p.font("serif", 138, 600); c = p.font("jost", 46, 500)
    for it, sh, a, b in [([("Bir damla.", s, 1440, 0, WH)], 1., 8, 48), ([("ISPARTA", s, 150, 20, WH), ("TÜRKİYE", c, 312, 16, WH), ("Rosa damascena", i, 368, 0, WH)], 1.1, 108, 176), ([("JEJU", s, 210, 34, GR), ("KORE", c, 372, 18, GR), ("Yeşil çay", p.font("italic", 66, 600), 432, 0, GR)], 0, 288, 352), ([("İki toprak.", s, 1440, 0, WH)], 1., 452, 492)]: L.append((p.text(0, it, sh), a, b))
    d = p.layers(); L.append((d["logo"][0], 508, 999)); L.append((d["tag"][0], 536, 999)); return L
def frame(n):
    if n < 72: im = gul(n)[0]
    elif n < 92: a, m = gul(n); im = a*(1-m[..., None])+isp(n-72)*m[..., None]
    elif n < 268: im = isp(n-72)
    elif n < 276: k = ez(267, 276, n); im = isp(n-72)*(1-k)+jej(n-268)*k
    elif n < 440: im = jej(n-268)
    elif n < 450: k = ez(439, 450, n); im = jej(n-268)*(1-k)+cay(n-440)*k
    elif n < 490: im = cay(n-440)
    elif n < 500: k = ez(489, 500, n); im = cay(n-440)*(1-k)+prod(n-490)*k
    else: im = prod(n-490)
    im = np.clip(im, 0, 1.2).astype("f4"); sm = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA); bl = cv2.GaussianBlur(np.clip(sm-.86, 0, None), (0, 0), 9); im += cv2.resize(bl, (W, H), interpolation=cv2.INTER_CUBIC)*(.5 if n < 490 else .15)
    X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); im *= (1-(.20 if n < 495 else .06)*np.clip(X*X*.6+Y*Y*.7-.3, 0, 1))[..., None]; im = np.clip(im, 0, 1)[..., ::-1]
    for a, t0, t1 in layers():
        if t0 <= n < t1: k = ez(t0, t0+12, n)*(1-ez(t1-10, t1, n)); b = np.roll(a, int((1-ez(t0, t0+18, n))*24), 0); al = b[..., 3:]*k; im = im*(1-al)+b[..., :3]*al
    im = im+np.random.default_rng(int(round(n*100))).normal(0, .0075, (H, W, 1)); return (np.clip(im, 0, 1)*255+.5).astype("u1").tobytes()
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    if sys.argv[1] == "--kare":
        ns = list(map(float, sys.argv[2].split(",")))
        with ProcessPoolExecutor(3) as ex:
            for n, b in zip(ns, ex.map(frame, ns)): cv2.imwrite(f"{sys.argv[3]}_{n:05.1f}.png", np.frombuffer(b, "u1").reshape(H, W, 3)[..., ::-1])
        sys.exit()
    OUT = int(sys.argv[3]) if len(sys.argv) > 3 else FPS      # çıktı kare hızı; ara kareler gerçekten çizilir
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(OUT), "-i", "-", "-i", sys.argv[2], "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-t", str(TOT/FPS), "-movflags", "+faststart", sys.argv[1]], stdin=subprocess.PIPE)
    with ProcessPoolExecutor(4) as ex:
        for b in ex.map(frame, [i*FPS/OUT for i in range(round(TOT*OUT/FPS))], chunksize=6): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
