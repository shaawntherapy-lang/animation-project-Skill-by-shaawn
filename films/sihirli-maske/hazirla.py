"""Kareleri, maskeyi, kutulari, dal golgesini ve yazilari film.cpp icin ham dosyaya cevirir."""
import cv2, numpy as np, os, math
from PIL import Image, ImageDraw, ImageFont
import sys
R = os.path.dirname(os.path.abspath(__file__)) + '/'
os.makedirs(R + 'h', exist_ok=True)
W, H = 2160, 3840
def yaz(ad, a):
    a = np.ascontiguousarray(a)
    a.tofile(R + 'h/' + ad + '.raw'); print(ad, a.shape, a.dtype)
def buyut(im, k=.10):
    im = cv2.bilateralFilter(im, 5, 9, 1.6)
    b = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    g = cv2.GaussianBlur(b, (0, 0), 1.8)
    return np.clip(b + k * (b - g), 0, 255).astype(np.uint8)
ac, ci, ka = [cv2.imread(R + n + '.png') for n in ('acik', 'ciplak', 'kapali')]
h, w = ac.shape[:2]
# --- maske alfa: beyaz kumas ile ciplak ten farki
_b = lambda a: cv2.GaussianBlur(a, (0, 0), 3).astype(np.float32)
sat = lambda a: (a.max(2) - a.min(2))
d = np.maximum(sat(_b(ci)) - sat(_b(ac)), np.abs(_b(ac) - _b(ci)).max(2) * .8)
dis = np.zeros((h, w), np.uint8); cv2.ellipse(dis, (478, 662), (300, 395), 0, 0, 360, 1, -1)
hsv = cv2.cvtColor(ac, cv2.COLOR_BGR2HSV)
m = ((d > 20) & (dis > 0)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
n, lb, st, _ = cv2.connectedComponentsWithStats(m)
m = (lb == 1 + st[1:, 4].argmax()).astype(np.uint8)
n, lb, st, _ = cv2.connectedComponentsWithStats(1 - m)          # kucuk delikleri kapat
for i in range(1, n):
    if st[i, 4] < 1800: m[lb == i] = 1
c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
dol = np.zeros_like(m); cv2.drawContours(dol, c, -1, 1, -1)     # deliksiz dis bicim
nn_, lb_, st_, cc_ = cv2.connectedComponentsWithStats(((dol > 0) & (m == 0)).astype(np.uint8))   # burun deligi: puruzsuz kenar
for i in range(1, nn_):
    if st_[i, 4] > 2000 and 690 < cc_[i][1] < 760:
        k_, _ = cv2.findContours((lb_ == i).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        b_ = np.zeros_like(m); cv2.fillPoly(b_, [cv2.convexHull(k_[0])], 1); m[cv2.GaussianBlur(b_.astype(np.float32), (0, 0), 6) > .5] = 0
def yum(a, s=1.3): return cv2.GaussianBlur(a.astype(np.float32), (0, 0), s)
A = yum(m); D = yum(dol)
# --- goz ve agiz bolgeleri (maske delikleri)
n, lb, st, cen = cv2.connectedComponentsWithStats(((dol > 0) & (m == 0)).astype(np.uint8))
bol = [(st[i], cen[i], i) for i in range(1, n) if st[i, 4] > 2000]
for s, cc, i in bol: print('delik', s, cc.round(1))
bol.sort(key=lambda t: t[1][1])
goz = sorted(bol[:2], key=lambda t: t[1][0]); agiz = bol[-1]
G = np.zeros((h, w), np.float32)
for s, cc, i in goz:
    e = cv2.erode((lb == i).astype(np.uint8), np.ones((9, 9), np.uint8)); G += yum(e, 4)
ag = yum(cv2.erode((lb == agiz[2]).astype(np.uint8), np.ones((9, 9), np.uint8)), 4)
# --- derinlik, sac, kisi (yumusak)
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
def el(cx, cy, rx, ry, p=1.): return np.clip(1 - ((xx - cx) / rx) ** 2 - ((yy - cy) / ry) ** 2, 0, 1) ** p
fark = np.abs(ci.astype(np.float32) - cv2.GaussianBlur(ci, (0, 0), 60)).max(2)
kisi = np.zeros((h, w), np.uint8)
cv2.ellipse(kisi, (445, 560), (335, 440), 0, 0, 360, 1, -1)
cv2.fillPoly(kisi, [np.array([(0, 1160), (30, 1120), (150, 985), (250, 955), (680, 960), (760, 980), (865, 1150), (941, 1170), (941, 1672), (0, 1672)])], 1)
kisiy = yum(kisi, 16)
der = .35 * yum(kisi, 45) + .45 * yum(el(470, 620, 380, 520, .5), 20) + .2 * yum(el(545, 690, 170, 200), 20)
sac = np.clip(yum(((np.hypot((xx - 440) / 400, (yy - 520) / 480) < 1)).astype(np.uint8), 20) - yum(dol, 22) * 1.2, 0, 1)
sac[yy > 950] *= np.clip(1 - (yy[yy > 950] - 950) / 60, 0, 1)
omuz = np.clip((yy - 900) / 400, 0, 1)
# --- kumas normali
l = cv2.GaussianBlur(cv2.cvtColor(ac, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 4.0)
gx = np.clip(cv2.Sobel(l, 5, 1, 0) * 4 + 128, 0, 255); gy = np.clip(cv2.Sobel(l, 5, 0, 1) * 4 + 128, 0, 255)
f8 = lambda a: (np.clip(a, 0, 1) * 255).astype(np.uint8)
yaz('ciplak', buyut(ci)[..., ::-1]); yaz('acik', buyut(ac)[..., ::-1]); yaz('kapali', buyut(ka)[..., ::-1])
# 4 kanalli yarim cozunurluk haritalar (w x h)
yaz('har1', np.dstack([f8(A), f8(D), f8(G), f8(ag)]))
yaz('har2', np.dstack([f8(der), f8(sac), f8(kisiy), f8(omuz)]))
yaz('har3', np.dstack([gx.astype(np.uint8), gy.astype(np.uint8)]))
yaz('har4', np.dstack([f8(yum(m, s_)) for s_ in (4, 12, 28, 60)]))
# --- agiz akisi
g1 = cv2.cvtColor(ac, 6); g2 = cv2.cvtColor(ka, 6)
fl = cv2.DISOpticalFlow_create(2).calc(g1, g2, None); fl = cv2.GaussianBlur(fl, (0, 0), 5) * ag[..., None]
yaz('akis', fl.astype(np.float32))
with open(R + 'h/goz.txt', 'w') as f:
    for s, cc, i in goz: f.write(f"{s[0]/w} {s[1]/h} {s[2]/w} {s[3]/h}\n")
cv2.imwrite(R + 'h/bak.jpg', cv2.resize(np.hstack([np.dstack([f8(A), f8(G + ag), f8(D)]), np.dstack([f8(der)] * 3), np.dstack([f8(sac), f8(kisiy), f8(omuz)])]), None, fx=.5, fy=.5))
# --- kutular
K = {'hyaluronic': [(2025, 22), (2543, 47), (2530, 285), (2497, 307), (1982, 267), (1980, 40), (2512, 68)],
     'collagen': [(1352, 29), (1876, 38), (1880, 262), (1862, 284), (1337, 268), (1321, 45), (1862, 62)],
     'cica': [(718, 45), (1246, 57), (1240, 278), (1215, 300), (690, 275), (684, 58), (1217, 76)],
     'aloe': [(82, 23), (608, 48), (597, 285), (555, 308), (41, 270), (41, 42), (580, 68)]}
sira = ['hyaluronic', 'collagen', 'cica', 'aloe']; ix = {'aloe': 0, 'cica': 1, 'collagen': 2, 'hyaluronic': 3}
SW, SH, sc = 1100, 1450, 3.
def nok(ad):
    o = []
    for j, (x, y) in enumerate(K[ad]):
        X = x * 3040 / 2576 - 760 * ix[ad]; Y = y * 400 / 339
        if Y > 160: Y += 740 - 160
        o.append((X / 2 + 320, Y / 2 + 115))
    return np.float32(o)
T = (nok('aloe') - np.float32([337, 122])) * sc + np.float32([35, 10])
print('hedef', T.round().tolist())
kutu = []
for ad in sira:
    im = cv2.imread(R + 'urun/' + ad + '.jpg'); p = nok(ad)
    M, _ = cv2.findHomography(p, T, 0); print(ad, 'hata', np.abs(cv2.perspectiveTransform(p[None], M)[0] - T).max().round(1))
    o = cv2.warpPerspective(im, M, (SW, SH), flags=cv2.INTER_LANCZOS4).astype(np.float32)
    o = np.clip(o + .45 * (o - cv2.GaussianBlur(o, (0, 0), 2.5)), 0, 255)
    a = np.zeros((SH, SW), np.uint8); cv2.fillPoly(a, [np.round(cv2.perspectiveTransform(p[None, :6], M)[0]).astype(np.int32)], 255)
    a = cv2.GaussianBlur(cv2.erode(a, np.ones((9, 9), np.uint8)), (0, 0), 1.3)
    kutu.append(np.dstack([o.astype(np.uint8)[..., ::-1], a]))
yaz('kutu', np.stack(kutu))
bk = np.hstack([(k[..., :3] * (k[..., 3:] / 255.) + np.array([90, 120, 150]) * (1 - k[..., 3:] / 255.)) for k in kutu])
cv2.imwrite(R + 'h/kutu.jpg', cv2.resize(bk.astype(np.uint8)[..., ::-1], None, fx=.5, fy=.5))
with open(R + 'h/alt.txt', 'w') as f: f.write(' '.join(f'{v}' for q in (T[4], T[3], T[2]) for v in q))
# --- ozyinelemeli dal (pencere golgesi)
rng = np.random.default_rng(7); dal = np.zeros((1400, 1400), np.uint8)
def dalla(x, y, a, u, k):
    if u < 13: return
    x2, y2 = x + math.cos(a) * u, y + math.sin(a) * u
    cv2.line(dal, (int(x * 16), int(y * 16)), (int(x2 * 16), int(y2 * 16)), 255, max(1, int(k)), cv2.LINE_AA, 4)
    if u < 75:
        for s in (-1, 1):
            b = a + s * rng.uniform(.5, 1.1); r = rng.uniform(17, 30)
            cv2.ellipse(dal, (int(x2 + math.cos(b) * r), int(y2 + math.sin(b) * r)), (int(r), int(r * .36)), math.degrees(b), 0, 360, 255, -1, cv2.LINE_AA)
    for s in (-1, 1): dalla(x2, y2, a + s * rng.uniform(.22, .55), u * rng.uniform(.70, .83), k * .68)
dalla(1380, 120, 2.72, 250, 17)
yaz('dal', np.dstack([cv2.GaussianBlur(dal, (0, 0), 5), cv2.GaussianBlur(dal, (0, 0), 16)]))
# --- yazilar
F = R + 'font/'
def font(it, b, wg=500):
    f = ImageFont.truetype(F + ('NI.ttf' if it else 'N.ttf'), b); f.set_variation_by_axes([wg, 72]); return f
def jost(b, wg=400):
    f = ImageFont.truetype(R + '../../fonts/jost.ttf', b); f.set_variation_by_axes([wg]); return f
N = (8, 28, 66)
Y = []  # (ad, resim, x, y)
def kel(ad, sat, f, cx, by, renk=N, ara=0):
    """satiri kelime kelime katman yapar; by = taban cizgisi"""
    ks = sat.split(' '); bos = f.getlength(' ') + ara * 2
    gen = [sum(f.getlength(ch) for ch in k) + ara * (len(k) - 1) if ara else f.getlength(k) for k in ks]
    x = cx - (sum(gen) + bos * (len(ks) - 1)) / 2
    for i, k in enumerate(ks):
        p = 40; im = Image.new('L', (int(gen[i]) + 2 * p + 30, int(f.size * 1.5) + 2 * p)); dr = ImageDraw.Draw(im); by0 = p + int(f.size * 1.05)
        if ara:
            xx_ = p
            for ch in k: dr.text((xx_, by0), ch, 255, font=f, anchor='ls'); xx_ += f.getlength(ch) + ara
        else: dr.text((p, by0), k, 255, font=f, anchor='ls')
        Y.append((ad, i, np.array(im), int(round(x - p)), by - by0, renk)); x += gen[i] + bos
c = W // 2
kel('a', 'Aradığı', font(0, 200), c, 2584)
kel('a', 'sihirli maskeyi', font(1, 318), c, 2860)
kel('a', 'bir türlü bulamayanlar için', font(0, 166), c, 3070)
kel('b', 'For those still searching for their magic mask', jost(62), c, 3188, N, 5)
U = [('Hiyalüronik', 'cildi nemlendirir', 'Hyaluronic Acid · hydrates', (38, 84, 138)), ('Kolajen', 'tazelik ve ferahlık', 'Collagen · fresh and comfortable', (160, 44, 110)),
     ('Cica', 'nemlendirir ve yumuşatır', 'Centella Asiatica · hydrates and softens', (28, 98, 88)), ('Aloe', 'kuru cildi yumuşatır', 'Aloe Vera · softens dry skin', (66, 104, 34))]
for i, (a, b, e, r) in enumerate(U):
    kel(f'u{i}', a, font(1, 300), c, 780, r); kel(f'u{i}', b, font(0, 132), c, 970, N); kel(f'u{i}', e, jost(60), c, 1085, N, 4)
kel('s', 'Aradığın maske', font(0, 190), c, 695); kel('s', 'burada.', font(1, 330), c, 965)
kel('t', 'EcoBe Vegan Ampul Yüz Maskesi', jost(76, 500), c, 1092, N, 3); kel('t', 'Four vegan ampoule sheet masks', jost(58), c, 1176, N, 5)
with open(R + 'h/yazi.txt', 'w') as f:
    b = b''; of = 0
    for ad, i, im, x, y, r in Y:
        f.write(f'{ad} {i} {im.shape[1]} {im.shape[0]} {x} {y} {r[0]} {r[1]} {r[2]} {of}\n'); b += im.tobytes(); of += im.size
open(R + 'h/yazi.raw', 'wb').write(b); print('yazi', len(Y))
