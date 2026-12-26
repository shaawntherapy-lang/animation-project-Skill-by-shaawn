"""Kamera arkası hikâyesi: bts_kurgu.py [urun|tarla]  -> outputs/bevira/bevira-blender-story[-tarla].mp4 (1080x1920, 30 fps, 10 sn)"""
import json, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = pathlib.Path(__file__).resolve().parents[2]/"outputs/bevira"; K = B/"kamera-arkasi"; W, H, WY = 1080, 1920, 345; ww, wh = 1000, 1204; TARLA = sys.argv[1:] == ["tarla"]
def font(n, s, w):
    f = ImageFont.truetype(str(B/f"fonts/{n}.ttf"), s); f.set_variation_by_axes([w]); return f
def text(name, rows):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im)
    for s, f, y, sp, c in rows:
        x = (W-sum(d.textlength(q, font=f)+sp for q in s)+sp)/2
        if sp:
            for q in s: d.text((x, y), q, font=f, fill=c); x += d.textlength(q, font=f)+sp
        else: d.text((x, y), s, font=f, fill=c)
    im.save(K/name)
bg = Image.new("RGB", (W, H)); px = bg.load()
for y in range(H):
    k = y/H; c = tuple(int(a+(b-a)*k) for a, b in zip((74, 24, 40), (30, 42, 32)))
    for x in range(W): px[x, y] = c
sh = Image.new("L", (W, H)); ImageDraw.Draw(sh).rounded_rectangle((40, WY+14, 40+ww, WY+wh+14), 26, fill=170); bg.paste((0, 0, 0), mask=sh.filter(ImageFilter.GaussianBlur(26))); bg.save(K/"bg.png")
m = Image.new("L", (ww*3, wh*3)); ImageDraw.Draw(m).rounded_rectangle((0, 0, ww*3-1, wh*3-1), 66, fill=255); m.resize((ww, wh), Image.LANCZOS).save(K/"mask.png")
CR, GO = (250, 240, 232, 255), (236, 190, 130, 255)
text("t.png", [("KAMERA ARKASI", font("jost", 32, 500), 176, 9, GO), ("Gül tarlası, Blender'da 3D" if TARLA else "Ürün sahnesi, Blender'da 3D", font("serif", 66, 600), 222, 0, CR)])
ST = [("1", "Modelleme", 0, 80), ("2", "Form", 80, 145), ("3", "Malzeme, etiket ve ışık", 145, 226)]
SH, FS, FT, OUTN = "shots", B/"bir-damla-iki-toprak-1080p60.mp4", "22.6", "bevira-blender-story.mp4"
if TARLA:
    ST = [("1", "Modelleme", 0, 80), ("2", "Yerleşim", 80, 205), ("3", "Malzeme ve ışık", 205, 266)]; SH, FS, FT, OUTN = "tarla_c", B/"bir-damla-iki-toprak.mp4", "3.35", "bevira-blender-story-tarla.mp4"; (K/SH).mkdir(exist_ok=True)
    z = 4; cur = Image.new("RGBA", (40*z, 52*z)); d = ImageDraw.Draw(cur); pt = [(4, 3), (4, 39), (12.5, 31), (18, 44), (24.5, 41), (19, 28.5), (31, 28.5)]; pt = [(x*z, y*z) for x, y in pt]
    d.polygon(pt, fill="white"); d.line(pt+pt[:2], fill="black", width=2*z+2, joint="curve"); cur = cur.resize((40, 52), Image.LANCZOS)
    for q in sorted((K/"tarla_t").glob("u_*.png")):                                      # fare imleci (konumu bts_tarla.py yazar)
        x, y, on = json.load(open(q.with_name(q.name.replace("u_", "c_")).with_suffix(".json"))); im = Image.open(q).convert("RGBA")
        if on:
            ri = Image.new("RGBA", (72*z, 72*z)); ImageDraw.Draw(ri).ellipse((4*z, 4*z, 68*z, 68*z), fill=(255, 255, 255, 60), outline=(255, 255, 255, 210), width=3*z); im.alpha_composite(ri.resize((72, 72), Image.LANCZOS), (int(x)-36, int(y)-36))
        im.alpha_composite(cur, (int(x)-4, int(y)-3)); im.convert("RGB").save(K/SH/q.name)
for i, (n, s, a, b) in enumerate(ST): text(f"s{i}.png", [(f"{n}  ·  {s}", font("serif", 60, 600), 1578, 0, CR)])
text("f.png", [("Blender render · ilk 3D sürüm" if TARLA else "Final render", font("jost", 38, 500), 1712, 5, CR if TARLA else (92, 28, 44, 255))])
D, X = ST[-1][3]/30, .4; T = 11.0 if TARLA else 10.0; cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "30", "-t", str(D), "-i", K/"bg.png", "-r", "30", "-i", K/SH/"u_%04d.png", "-loop", "1", "-r", "30", "-t", str(D), "-i", K/"mask.png"]
for q in ("t", "s0", "s1", "s2", "f"): cmd += ["-loop", "1", "-r", "30", "-t", str(T), "-i", K/f"{q}.png"]
cmd += ["-ss", FT, "-t", str(T-D+X), "-i", FS, "-ss", "4.85", "-t", str(T), "-i", B/"ses/muzik-2.mp3"]
f = f"[1]scale={ww}:{wh}:flags=lanczos,format=rgba[u];[2]format=gray[m];[u][m]alphamerge[w];[0][w]overlay=40:{WY}[a0];[a0][3]overlay[a1];"
for i, (_, _, a, b) in enumerate(ST): f += f"[{4+i}]format=rgba,fade=in:st={a/30}:d=0.2:alpha=1[l{i}];[a{i+1}][l{i}]overlay=enable='between(t,{a/30},{b/30-.02})'[a{i+2}];"
f += f"[8]fps=30,settb=AVTB,setsar=1,format=yuv420p[v];[7]format=rgba,fade=in:st=0.4:d=0.3:alpha=1[ft];[v][ft]overlay=shortest=1,settb=AVTB,format=yuv420p[fin];[a4]fps=30,settb=AVTB,setsar=1,format=yuv420p[ui];[ui][fin]xfade=transition=fade:duration={X}:offset={D-X}[o];[9]afade=t=in:d=0.15,afade=t=out:st={T-1.3}:d=1.3,volume=4.5dB,alimiter=limit=0.84:level=false[au]"
subprocess.run([*map(str, cmd), "-filter_complex", f, "-map", "[o]", "-map", "[au]", "-t", str(T), "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", str(B/OUTN)], check=True)
