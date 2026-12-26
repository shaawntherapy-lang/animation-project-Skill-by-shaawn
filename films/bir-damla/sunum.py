"""Kareleri birleştirir: tarla (Blender) -> ürün (Blender) -> asıl film.  sunum.py -> outputs/bevira/bevira-sunum.mp4 (1080x1920, 60 fps)"""
import json, math, pathlib, subprocess
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont
B = pathlib.Path(__file__).resolve().parents[2]/"outputs/bevira"; K = B/"kamera-arkasi"; W, H, WY, ww, wh = 1080, 1920, 345, 1000, 1204
def font(n, s, w): f = ImageFont.truetype(str(B/f"fonts/{n}.ttf"), s); f.set_variation_by_axes([w]); return f
CR, GO = (250, 240, 232, 255), (236, 190, 130, 255); BG = Image.open(K/"bg.png").convert("RGBA"); MASK = Image.open(K/"mask.png").convert("L"); SE, SM, JO = font("serif", 66, 600), font("serif", 60, 600), font("jost", 32, 500)
def put(im, s, f, y, sp, c, a=1.):
    l = Image.new("RGBA", im.size); d = ImageDraw.Draw(l); x = (W-sum(d.textlength(q, font=f)+sp for q in s)+sp)/2 if sp else (W-d.textlength(s, font=f))/2; c = (*c[:3], int(255*a))
    if sp:
        for q in s: d.text((x, y), q, font=f, fill=c); x += d.textlength(q, font=f)+sp
    else: d.text((x, y), s, font=f, fill=c)
    im.alpha_composite(l)
z = 4; CUR = Image.new("RGBA", (40*z, 52*z)); d = ImageDraw.Draw(CUR); pt = [(x*z, y*z) for x, y in [(4, 3), (4, 39), (12.5, 31), (18, 44), (24.5, 41), (19, 28.5), (31, 28.5)]]; d.polygon(pt, fill="white"); d.line(pt+pt[:2], fill="black", width=2*z+2, joint="curve"); CUR = CUR.resize((40, 52), Image.LANCZOS)
RI = Image.new("RGBA", (72*z, 72*z)); ImageDraw.Draw(RI).ellipse((4*z, 4*z, 68*z, 68*z), fill=(255, 255, 255, 60), outline=(255, 255, 255, 210), width=3*z); RI = RI.resize((72, 72), Image.LANCZOS)
def ez(a, b, x): t = min(1, max(0, (x-a)/(b-a))); return t*t*(3-2*t)
def urun_imlec(n): k = n/225; az = -48+66*ez(0, .78, k)-15*ez(.70, 1, k); el = 26-19*ez(.05, .9, k); return 480-az*6, 700+(el-16)*9, 1        # bts_ui.py kamerasıyla aynı dönüş
PART = [("isp_t", 262, "Isparta tarlası, Blender'da", [("1  ·  AI görselden 3D yüzey", 0, 72), ("2  ·  Doku", 72, 108), ("3  ·  Yerleşim", 108, 238), ("4  ·  Kamera", 238, 262)]),
        ("shots", 226, "Ürün sahnesi, Blender'da 3D", [("1  ·  Modelleme", 0, 80), ("2  ·  Form", 80, 145), ("3  ·  Malzeme, etiket ve ışık", 145, 226)])]
O = K/"sunum"; O.mkdir(exist_ok=True); [p.unlink() for p in O.glob("*.jpg")]
def ui(a):
    i, d_, n, ti, st = a; q = K/d_/f"u_{n:04d}.png"; s = Image.open(q).convert("RGBA"); x, y, on = json.load(open(K/d_/f"c_{n:04d}.json")) if d_ == "isp_t" else urun_imlec(n)
    if on: s.alpha_composite(RI, (max(0, int(x)-36), max(0, int(y)-36)))
    s.alpha_composite(CUR, (max(0, int(x)-4), max(0, int(y)-3))); im = BG.copy(); im.paste(s.convert("RGB").resize((ww, wh), Image.LANCZOS), (40, WY), MASK); put(im, "KAMERA ARKASI", JO, 176, 9, GO); put(im, ti, SE, 222, 0, CR)
    for t, p, e in st:
        if p <= n < e: put(im, t, SM, 1578, 0, CR, min(1, (n-p+1)/6))
    im.convert("RGB").save(O/f"{i:04d}.jpg", quality=96, subsampling=0)
J = []
for d_, N, ti, st in PART: J += [(len(J)+k, d_, k, ti, st) for k in range(N)]
with ProcessPoolExecutor(4) as ex: list(ex.map(ui, J, chunksize=8))
NU = len(J); NC = 36                                                      # ara kart
for k in range(NC): im = BG.crop((0, 0, 1, H)).resize((W, H)); a = min(1, k/8); put(im, "VE SONUÇ", JO, 850, 9, GO, a); put(im, "Bir damla, iki toprak", font("serif", 92, 600), 905, 0, CR, a); im.convert("RGB").save(O/f"{NU+k:04d}.jpg", quality=96, subsampling=0)
T1 = (NU+NC)/30; X = .3; FD = 25.58; TT = T1-X+FD
f = (f"[0]fps=60,settb=AVTB,setsar=1,format=yuv420p[a];[1:v]fps=60,settb=AVTB,setsar=1,format=yuv420p[b];[a][b]xfade=transition=fade:duration={X}:offset={T1-X}[v];"
     f"[2]atrim=0:{T1},afade=t=in:d=0.15,afade=t=out:st={T1-1.6}:d=1.5,volume=4.5dB,alimiter=limit=0.84:level=false,aresample=48000[m];[1:a]aresample=48000,adelay={int((T1-X)*1000)}:all=1[n];[m][n]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.86:level=false[au]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(O/"%04d.jpg"), "-i", str(B/"bir-damla-iki-toprak-1080p60.mp4"), "-ss", "4.85", "-i", str(B/"ses/muzik-2.mp3"), "-filter_complex", f, "-map", "[v]", "-map", "[au]", "-t", f"{TT:.3f}", "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(B/"bevira-sunum.mp4")], check=True); print(T1, TT)
