"""Çizilen kareler + Türkçe yazılar + logo + renk geçişi -> sessiz video.  yazi.py [--test sn,sn,...]"""
import sys, subprocess, pathlib, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = pathlib.Path(__file__).resolve().parents[2]/"outputs/bevira"; K = B/"sekiz"; W, H, N = 1080, 1920, 1500
def font(n, s, w): f = ImageFont.truetype(str(B/f"fonts/{n}.ttf"), s); f.set_variation_by_axes([w]); return f
NA, BR, WH = (16, 62, 104), (98, 52, 34), (255, 255, 255)
def layer(draw, glow, ga):                                     # yazı katmanı: ön çarpımlı RGB + alfa, sadece dolu kutu
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw(ImageDraw.Draw(l), l); a = l.getchannel("A"); bb = a.getbbox(); p = 90; bb = (max(0, bb[0]-p), max(0, bb[1]-p), min(W, bb[2]+p), min(H, bb[3]+p))
    a = np.asarray(a.crop(bb), "f4")/255; c = np.asarray(l.convert("RGB").crop(bb), "f4"); g = np.asarray(l.getchannel("A").filter(ImageFilter.GaussianBlur(26)).crop(bb), "f4")/255; g = np.clip(g*2.2, 0, 1)*ga
    al = a+g*(1-a); rgb = c*a[..., None]+np.array(glow, "f4")*(g*(1-a))[..., None]; return bb, rgb, al[..., None]
def txt(items, glow=WH, ga=.0):
    def dr(d, l):
        for s, f, y, c, sp in items:
            w = sum(d.textlength(q, font=f)+sp for q in s)-sp if sp else d.textlength(s, font=f); x = (W-w)/2
            if sp:
                for q in s: d.text((x, y), q, font=f, fill=c); x += d.textlength(q, font=f)+sp
            else: d.text((x, y), s, font=f, fill=c, features=["lnum"])
    return layer(dr, glow, ga)
def logo(y, h):
    im = Image.open(B/"assets/logo_organics.png").convert("RGBA"); im = im.crop(im.getchannel("A").getbbox()); im = im.resize((round(im.width*h/im.height), h), Image.LANCZOS)
    return layer(lambda d, l: l.alpha_composite(im, ((W-im.width)//2, y)), WH, .0)
P = lambda i: 5.9+.75+.68*i
L = [(txt([("Cildin", font("serif", 128, 500), 420, BR, 0), ("susadı mı?", font("serif", 128, 500), 556, BR, 0)]), .1, 1.8)]
for i in range(8): L.append((txt([(str(i+1), font("serif", 300, 500), 1060, NA, 0)], WH, .55), P(i)-.02, P(i+1)-.02 if i < 7 else 12.62))
L += [(txt([("katman", font("jost", 60, 500), 1392, NA, 6)], WH, .55), P(0)-.02, 12.62), (txt([("Hiyalüronik Asit", font("serif", 92, 550), 1462, NA, 0)], WH, .75), P(7)-.35, 12.62),
      (txt([("Derinlemesine nem.", font("serif", 112, 500), 300, NA, 0)]), 14.55, 18.12),
      (logo(130, 210), 20.0, 99), (txt([("EcoBe Hyaluronic Acid Boosting Ampoule", font("jost", 42, 500), 374, NA, 0)], WH, .5), 21.0, 99), (txt([("Az karmaşa. Daha çok özen.", font("italic", 62, 500), 436, NA, 0)], WH, .5), 21.6, 99)]
def ez(a, b, x): t = min(1., max(0., (x-a)/(b-a))); return t*t*(3-2*t)
def comp(f, n):
    t = n/60; f = f.astype("f4")
    for k, (((x0, y0, x1, y1), rgb, al), a, b) in enumerate(L):
        if not a <= t < b: continue
        num = 1 <= k <= 7; o = ez(a, a+(.14 if 1 <= k <= 8 else .55), t)*(1-ez(b-(.10 if num else .35), b, t)); dy = round((1-ez(a, a+(.22 if 1 <= k <= 8 else .8), t))*(26 if 1 <= k <= 8 else 34)); s = f[y0+dy:y1+dy, x0:x1]; h = s.shape[0]; s *= 1-al[:h]*o; s += rgb[:h]*o
    e = ez(24.05, 24.92, t)
    if e: f = f*(1-e)+np.array((233, 246, 253), "f4")*e
    return np.clip(f+.5, 0, 255).astype("u1")
if __name__ == "__main__":
    if len(sys.argv) > 1:
        for s in sys.argv[2].split(","):
            n = round(float(s)*60); r = subprocess.run([str(K/"film"), str(K/"tex"), str(W), str(H), str(n), "1"], capture_output=True).stdout; Image.fromarray(comp(np.frombuffer(r, "u1").reshape(H, W, 3), n)).save(K/f"t/y_{n:04d}.png")
        sys.exit()
    (K/"liste.txt").write_text("".join(f"file 'parca/{i:04d}.mkv'\n" for i in range(0, N, 75)))
    r = subprocess.Popen(f"ffmpeg -v error -f concat -safe 0 -i liste.txt -f rawvideo -pix_fmt rgb24 -".split(), cwd=K, stdout=subprocess.PIPE)
    w = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -framerate 60 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 14 -color_primaries bt709 -color_trc bt709 -colorspace bt709 sessiz.mp4".split(), cwd=K, stdin=subprocess.PIPE)
    n = 0
    while len(b := r.stdout.read(W*H*3)) == W*H*3: w.stdin.write(comp(np.frombuffer(b, "u1").reshape(H, W, 3), n).tobytes()); n += 1
    w.stdin.close(); w.wait(); print(n, "kare")
