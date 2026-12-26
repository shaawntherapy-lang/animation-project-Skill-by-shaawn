"""Kurgu + son işlem: geçişler, ışık huzmesi, bloom, vinyet, yazılar, logo. post.py <kareler> <ses.wav> <çıktı.mp4> [tek kare no]"""
import sys, pathlib, subprocess, numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FR = pathlib.Path(sys.argv[1]); B = pathlib.Path(__file__).resolve().parents[2]/"outputs/bevira"; W, H, FPS, TOT = 1080, 1920, 24, 394
CUTS = [("A", 0, 80), ("B", 70, 176), ("C", 238, 34), ("D", 272, 122)]
def font(n, s, w=500):
    f = ImageFont.truetype(str(B/f"fonts/{n}.ttf"), s); f.set_variation_by_axes([w]); return f
def load(s, i): return np.asarray(Image.open(FR/f"{s}_{i+1:04d}.png").convert("RGB").resize((W, H), Image.LANCZOS), "f")/255
def blur(a, r, k=4):
    """Kayan noktalı bulanıklık (PIL'inki yalnız 8 bit çalışır)."""
    im = [np.asarray(Image.fromarray(gaussian_filter(np.asarray(Image.fromarray(a[..., c].astype("f")).resize((W//k, H//k), Image.BILINEAR)), r/k)).resize((W, H), Image.BICUBIC)) for c in range(3)]; return np.stack(im, -1)
def rays(a, g):
    """Hacimsel ışık: parlak bölgeyi güneşten dışarı doğru yayar."""
    s = np.asarray(Image.fromarray((np.clip(a, 0, 1)*255).astype("u1")).resize((270, 480), Image.BILINEAR), "f")/255; l = s.min(-1); top = l[:260]
    m = top > (.90 if g < .5 else .985)
    if m.sum() < 25: return 0
    if m.mean() > .06: return 0                                   # güneş değil, parlak gök
    ys, xs = np.where(m); cx, cy = np.median(xs), np.median(ys); lum = s.mean(-1); src = np.clip((lum-.60)/.4, 0, 1)*np.exp(-(((np.arange(270)-cx)[None]/95)**2+((np.arange(480)-cy)[:, None]/95)**2)); Y, X = np.mgrid[0:480, 0:270]; acc = np.zeros((480, 270), "f")
    for k in range(40):
        q = 1-k/40*.88; acc += src[np.clip((cy+(Y-cy)*q), 0, 479).astype(int), np.clip((cx+(X-cx)*q), 0, 269).astype(int)]*(.965**k)
    acc = np.asarray(Image.fromarray(gaussian_filter(acc/40, 2).astype("f")).resize((W, H), Image.BICUBIC)); return acc[..., None]*np.array([1, .86, .66] if g < .5 else [.92, 1, .94], "f")
def ez(a, b, x): t = min(1, max(0, (x-a)/(b-a))); return t*t*(3-2*t)
def text(size, items, shadow):
    """items: (yazı, font, y, harf aralığı, renk). RGBA katman döndürür."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for s, f, y, sp, col in items:
        w = sum(d.textlength(c, font=f)+sp for c in s)-sp if sp else d.textlength(s, font=f); x = (W-w)/2
        if sp:
            for c in s: d.text((x, y), c, font=f, fill=col); x += d.textlength(c, font=f)+sp
        else: d.text((x, y), s, font=f, fill=col)
    if shadow:
        a = im.getchannel("A").filter(ImageFilter.GaussianBlur(16)).point(lambda v: min(255, int(v*shadow))); sh = Image.new("RGBA", (W, H), (60, 15, 25, 0)); sh.putalpha(a); im = Image.alpha_composite(sh, im)
    return np.asarray(im, "f")/255
WH = (255, 255, 255, 255); DK = (92, 28, 44, 255); GR = (24, 74, 48, 255); LAY = {}
def layers():
    if LAY: return LAY
    s, i, j = font("serif", 132, 600), font("italic", 62, 500), font("jost", 34, 400)
    LAY["a1"] = (text(0, [("Bir damla.", s, 1460, 0, WH)], .9), 6, 34); LAY["a2"] = (text(0, [("İki toprak.", s, 1460, 0, WH)], .9), 36, 68)
    LAY["b1"] = (text(0, [("ISPARTA", font("serif", 138, 600), 250, 20, WH), ("Rosa damascena", i, 412, 0, WH)], .7), 84, 134)
    LAY["b2"] = (text(0, [("JEJU", font("serif", 138, 600), 250, 34, GR), ("Yeşil çay", font("italic", 66, 600), 412, 0, GR)], 0), 178, 232)
    lg = Image.open(B/"assets/logo_organics.png").convert("RGBA"); lg = lg.crop(lg.getchannel("A").getbbox()); lg = lg.resize((370, int(lg.height*370/lg.width)), Image.LANCZOS); im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); im.paste(lg, ((W-370)//2, 100)); LAY["logo"] = (np.asarray(im, "f")/255, 300, 999)
    LAY["tag"] = (text(0, [("Az karmaşa. Daha çok özen.", font("italic", 66, 600), 100+lg.height+22, 0, DK)], 0), 350, 999); return LAY
def frame(n):
    img = None
    for s, st, ln in CUTS:
        if st <= n < st+ln:
            a = load(s, n-st)
            if img is None: img = a
            else: k = ez(0, 1, (n-st+1)/(10 if s == "B" else 8)); img = img*(1-k)+a*k
    inB = min(ez(66, 84, n), 1-ez(234, 246, n)); inD = n >= 272
    if inB > 0: img = img+rays(img, ez(140, 175, n))*1.15*inB
    th = .93 if inD else .80+.17*ez(140, 165, n); br = np.clip(img-th, 0, None); img = img+blur(br, 14)*.55+blur(br, 60)*(.35 if inD else .9-.5*ez(140, 165, n))     # bloom
    fl = max(0, 1-abs(n-76)/7)*.38+max(0, 1-abs(n-242)/6)*.35; img = img*(1-fl)+fl*np.array([1, .93, .90] if n < 150 else [.93, 1, .95])
    Y, X = np.mgrid[-1:1:H*1j, -1:1:W*1j]; img = img*(1-(.20 if not inD else .10)*np.clip((X**2*.7+Y**2*.8)-.35, 0, 1))[..., None]
    img = np.clip(img, 0, 1); m = img.mean(-1, keepdims=True); img = m+(img-m)*1.06
    for a, t0, t1 in layers().values():
        if t0 <= n < t1:
            k = ez(t0, t0+10, n)*(1-ez(t1-8, t1, n)); dy = int((1-ez(t0, t0+16, n))*26); b = np.roll(a, dy, 0); al = b[..., 3:]*k; img = img*(1-al)+b[..., :3]*al
    img = img+np.random.default_rng(n).normal(0, .007, (H, W, 1)); return (np.clip(img, 0, 1)*255+.5).astype("u1").tobytes()
if __name__ == "__main__":
    if len(sys.argv) > 4:
        for n in map(int, sys.argv[4].split(",")): Image.frombytes("RGB", (W, H), frame(n)).save(f"{sys.argv[3]}_{n}.png")
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", sys.argv[2], "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-t", str(TOT/FPS), "-movflags", "+faststart", sys.argv[3]], stdin=subprocess.PIPE)
    with ProcessPoolExecutor(4) as ex:
        for b in ex.map(frame, range(TOT), chunksize=2): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
