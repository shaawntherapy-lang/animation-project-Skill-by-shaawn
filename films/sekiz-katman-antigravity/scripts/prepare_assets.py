#!/usr/bin/env python3
"""
Prepares all binary assets for the C++20 EcoBe film renderer:
1. Unwraps the EcoBe label cylindrically from assets/product.jpg into build/assets/label.bin
   (preserving exact photo typography, line art, and vivid light-blue color).
2. Crops and scales assets/logo.png into build/assets/logo.bin (y=135..310).
3. Rasterizes all Turkish typography overlays using assets/serif.ttf, italic.ttf, jost.ttf
   following log/gpt-yon.md & log/gpt-elestiri1.md exact safe zones (x in 90..990, y in 130..1600).
"""

import os
import struct
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

LANCZOS = getattr(Image, "Resampling", Image).LANCZOS

OUT_DIR = "build/assets"
REF_W = 1080
REF_H = 1920


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def bilinear_sample(img: np.ndarray, x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Vectorized bilinear sample on HxWx3 float32 array."""
    h, w, _ = img.shape
    x = np.clip(x, 0.0, w - 1.001)
    y = np.clip(y, 0.0, h - 1.001)
    x0 = np.floor(x).astype(np.int32)
    y0 = np.floor(y).astype(np.int32)
    x1 = np.minimum(x0 + 1, w - 1)
    y1 = np.minimum(y0 + 1, h - 1)
    fx = (x - x0)[..., None]
    fy = (y - y0)[..., None]
    c00 = img[y0, x0]
    c10 = img[y0, x1]
    c01 = img[y1, x0]
    c11 = img[y1, x1]
    return (
        c00 * (1.0 - fx) * (1.0 - fy)
        + c10 * fx * (1.0 - fy)
        + c01 * (1.0 - fx) * fy
        + c11 * fx * fy
    )


def prepare_bottle_label() -> None:
    """
    Extract and cylindrically unwrap the light-blue label from assets/product.jpg.
    Brief specs:
      product.jpg: 1000x1000
      body x: 337..662 (centre 499.5, radius 162.5)
      label/blue zone y: 460..838
    Texture layout:
      W_tex = 1024 (theta in [-pi, +pi], u=0.5 is front +Z, u=0.25..0.75 is front half)
      H_tex = 512  (v=0 is top of label y=462, v=1 is bottom of label y=836)
    """
    src = np.asarray(Image.open("assets/product.jpg").convert("RGB"), dtype=np.float32)

    cx = 499.5
    r_sample = 159.0
    y_top = 462.0
    y_bot = 836.0

    w_tex = 1024
    h_tex = 512

    u = (np.arange(w_tex, dtype=np.float32) + 0.5) / w_tex
    v = (np.arange(h_tex, dtype=np.float32) + 0.5) / h_tex
    uu, vv = np.meshgrid(u, v)

    theta = (uu - 0.5) * (2.0 * math.pi)
    y_src = y_top + vv * (y_bot - y_top)

    max_front = math.radians(79.0)
    theta_clamped = np.clip(theta, -max_front, max_front)
    x_src = cx + r_sample * np.sin(theta_clamped)
    front_rgb = bilinear_sample(src, x_src, y_src)

    # Clean light-blue vertical profile from text-free left/right strips for rear of cylinder
    y_grid_1d = y_top + v * (y_bot - y_top)
    left_strip_xs = np.linspace(347.0, 358.0, 12, dtype=np.float32)
    xx_l, yy_l = np.meshgrid(left_strip_xs, y_grid_1d)
    left_strip = bilinear_sample(src, xx_l, yy_l).mean(axis=1)

    right_strip_xs = np.linspace(643.0, 652.0, 10, dtype=np.float32)
    xx_r, yy_r = np.meshgrid(right_strip_xs, y_grid_1d)
    right_strip = bilinear_sample(src, xx_r, yy_r).mean(axis=1)

    back_col = 0.55 * left_strip + 0.45 * right_strip
    top_clean_xs = np.linspace(425.0, 550.0, 20, dtype=np.float32)
    top_clean_ys = np.linspace(466.0, 488.0, 8, dtype=np.float32)
    xx_t, yy_t = np.meshgrid(top_clean_xs, top_clean_ys)
    mid_blue = bilinear_sample(src, xx_t, yy_t).mean(axis=(0, 1))
    back_profile = 0.72 * back_col + 0.28 * mid_blue[None, :]
    back_rgb = np.broadcast_to(back_profile[:, None, :], (h_tex, w_tex, 3))

    abs_th = np.abs(theta)
    edge0 = math.radians(74.0)
    edge1 = math.radians(86.0)
    t_back = np.clip((abs_th - edge0) / (edge1 - edge0), 0.0, 1.0)
    t_back = t_back * t_back * (3.0 - 2.0 * t_back)

    final_rgb = front_rgb * (1.0 - t_back[..., None]) + back_rgb * t_back[..., None]
    final_u8 = np.clip(np.rint(final_rgb), 0, 255).astype(np.uint8)

    out_path = os.path.join(OUT_DIR, "label.bin")
    with open(out_path, "wb") as f:
        f.write(struct.pack("<II", w_tex, h_tex))
        f.write(final_u8.tobytes())
    print(f"[assets] Wrote {out_path} ({w_tex}x{h_tex})")


def write_rgba_overlay(name: str, img: Image.Image, pos_x: int, pos_y: int) -> None:
    """Save RGBA overlay with reference 1080x1920 placement and enforce strict safe bounds."""
    rgba = img.convert("RGBA")
    w, h = rgba.size
    if pos_x < 90 or pos_x + w > 990 or pos_y < 130 or pos_y + h > 1600:
        raise ValueError(
            f"Overlay '{name}' out of safe bounds! "
            f"x=[{pos_x}, {pos_x + w}], y=[{pos_y}, {pos_y + h}] "
            f"(must fit inside x=90..990, y=130..1600)"
        )
    arr = np.asarray(rgba, dtype=np.uint8)
    out_path = os.path.join(OUT_DIR, f"{name}.bin")
    with open(out_path, "wb") as f:
        f.write(struct.pack("<IIii", w, h, pos_x, pos_y))
        f.write(arr.tobytes())
    print(f"[assets] Wrote {out_path} ({w}x{h} at x={pos_x}..{pos_x+w}, y={pos_y}..{pos_y+h})")


def prepare_logo() -> None:
    """Logo in Act 4: x=365..715, y=135..315 (per gpt-yon.md)."""
    logo = Image.open("assets/logo.png").convert("RGBA")
    bbox = logo.getbbox()
    if bbox is not None:
        logo = logo.crop(bbox)
    lw, lh = logo.size
    target_h = 172
    scale = target_h / float(lh)
    target_w = int(round(lw * scale))
    if target_w > 330:
        scale = 330.0 / float(lw)
        target_w = 330
        target_h = int(round(lh * scale))
    logo_resized = logo.resize((target_w, target_h), LANCZOS)
    pos_x = (REF_W - target_w) // 2
    pos_y = 140
    write_rgba_overlay("logo", logo_resized, pos_x, pos_y)


def load_font(path: str, size_px: int, target_weight: int = 400) -> ImageFont.FreeTypeFont:
    font = ImageFont.truetype(path, size_px)
    try:
        if hasattr(font, "get_variation_axes"):
            axes = font.get_variation_axes()
            if axes:
                vals = []
                for ax in axes:
                    ax_name = ax.get("name", b"")
                    if isinstance(ax_name, bytes):
                        ax_name = ax_name.decode("utf-8", errors="ignore")
                    ax_min = ax["minimum"]
                    ax_max = ax["maximum"]
                    ax_def = ax["default"]
                    if ax_name.lower() in ("weight", "wght"):
                        vals.append(max(ax_min, min(ax_max, target_weight)))
                    else:
                        vals.append(ax_def)
                font.set_variation_by_axes(vals)
    except Exception:
        pass
    return font


def render_text_sprite(
    name: str,
    text: str,
    font_path: str,
    font_size: int,
    color_rgba: tuple,
    center_x: int,
    center_y: int,
    max_width: int = 860,
    target_weight: int = 400,
    halo_rgba: tuple = (242, 249, 255, 55),
    halo_radius: int = 7,
    letter_spacing: float = 0.0,
) -> None:
    """Renders 2x supersampled Turkish typography at exact (center_x, center_y)."""
    ss = 2
    cur_size = font_size

    def measure_text(sz: int):
        fnt = load_font(font_path, sz * ss, target_weight)
        tmp = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
        drw = ImageDraw.Draw(tmp)
        if abs(letter_spacing) < 1e-4:
            bb = drw.textbbox((0, 0), text, font=fnt)
            return fnt, bb[2] - bb[0], bb[3] - bb[1], bb
        else:
            x_cur = 0.0
            min_y = 10**9
            max_y = -10**9
            min_x = 10**9
            max_x = -10**9
            for idx, ch in enumerate(text):
                bb = drw.textbbox((x_cur, 0), ch, font=fnt)
                min_x = min(min_x, bb[0])
                min_y = min(min_y, bb[1])
                max_x = max(max_x, bb[2])
                max_y = max(max_y, bb[3])
                adv = drw.textlength(ch, font=fnt)
                x_cur += adv + (letter_spacing * ss if idx < len(text) - 1 else 0.0)
            return fnt, max_x - min_x, max_y - min_y, (min_x, min_y, max_x, max_y)

    font, tw_2x, th_2x, bb = measure_text(cur_size)
    while tw_2x / ss > max_width and cur_size > 16:
        cur_size = max(16, int(cur_size * (max_width / (tw_2x / ss)) * 0.96))
        font, tw_2x, th_2x, bb = measure_text(cur_size)

    pad = (halo_radius + 4) * ss
    cw = int(math.ceil(tw_2x)) + 2 * pad
    ch = int(math.ceil(th_2x)) + 2 * pad
    if cw % 2 == 1:
        cw += 1
    if ch % 2 == 1:
        ch += 1

    halo_img = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    halo_draw = ImageDraw.Draw(halo_img)
    txt_img = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    txt_draw = ImageDraw.Draw(txt_img)

    ox = pad - bb[0]
    oy = pad - bb[1]

    def draw_str(draw_obj, fill):
        if abs(letter_spacing) < 1e-4:
            draw_obj.text((ox, oy), text, font=font, fill=fill)
        else:
            x_cur = ox
            for idx, ch in enumerate(text):
                draw_obj.text((x_cur, oy), ch, font=font, fill=fill)
                adv = draw_obj.textlength(ch, font=font)
                x_cur += adv + (letter_spacing * ss if idx < len(text) - 1 else 0.0)

    if halo_rgba[3] > 0 and halo_radius > 0:
        draw_str(halo_draw, (halo_rgba[0], halo_rgba[1], halo_rgba[2], halo_rgba[3]))
        halo_img = halo_img.filter(ImageFilter.GaussianBlur(radius=halo_radius * ss))

    draw_str(txt_draw, color_rgba)
    combined = Image.alpha_composite(halo_img, txt_img)
    final_img = combined.resize((cw // ss, ch // ss), LANCZOS)

    fw, fh = final_img.size
    pos_x = center_x - fw // 2
    pos_y = center_y - fh // 2
    pos_x = max(92, min(988 - fw, pos_x))
    pos_y = max(132, min(1598 - fh, pos_y))
    write_rgba_overlay(name, final_img, pos_x, pos_y)


def prepare_all_text() -> None:
    serif = "assets/serif.ttf"
    italic = "assets/italic.ttf"
    jost = "assets/jost.ttf"

    # Act 1 (0.1 - 1.8 s): "Cildin susadı mı?" — x=110..970, y=250..440, dark umber #49372D
    render_text_sprite(
        name="text_act1",
        text="Cildin susadı mı?",
        font_path=serif,
        font_size=78,
        color_rgba=(73, 55, 45, 255),
        center_x=540,
        center_y=335,
        max_width=820,
        target_weight=430,
        halo_rgba=(247, 232, 212, 70),
        halo_radius=8,
    )

    # Act 2 (6.65 + 0.68*i s): right-hand counter x=775..985, y=670..930; "katman" x=750..990, y=940..1020
    # At 8th: "Hiyalüronik Asit" centred x=100..980, y=1390..1550. Ink #245270
    for digit in range(1, 9):
        render_text_sprite(
            name=f"text_num_{digit}",
            text=str(digit),
            font_path=serif,
            font_size=215,
            color_rgba=(36, 82, 112, 255),
            center_x=880,
            center_y=800,
            max_width=190,
            target_weight=380,
            halo_rgba=(240, 249, 255, 90),
            halo_radius=9,
        )

    render_text_sprite(
        name="text_katman",
        text="katman",
        font_path=jost,
        font_size=44,
        color_rgba=(36, 82, 112, 248),
        center_x=872,
        center_y=978,
        max_width=215,
        target_weight=430,
        halo_rgba=(240, 249, 255, 80),
        halo_radius=7,
        letter_spacing=3.0,
    )

    render_text_sprite(
        name="text_hyaluronic",
        text="Hiyalüronik Asit",
        font_path=serif,
        font_size=68,
        color_rgba=(36, 82, 112, 255),
        center_x=540,
        center_y=1470,
        max_width=840,
        target_weight=440,
        halo_rgba=(242, 250, 255, 110),
        halo_radius=9,
    )

    # Act 3 (14.55 - 18.1 s): "Derinlemesine nem." — x=100..980, y=215..410, deep blue #214C69
    render_text_sprite(
        name="text_act3",
        text="Derinlemesine nem.",
        font_path=serif,
        font_size=74,
        color_rgba=(33, 76, 105, 255),
        center_x=540,
        center_y=275,
        max_width=840,
        target_weight=430,
        halo_rgba=(240, 249, 255, 85),
        halo_radius=8,
    )

    # Act 4 (21.0 s): "EcoBe Hyaluronic Acid Boosting Ampoule" — UNDER LOGO y=320..430, ink #24485D
    render_text_sprite(
        name="text_act4_prod",
        text="EcoBe Hyaluronic Acid Boosting Ampoule",
        font_path=jost,
        font_size=40,
        color_rgba=(36, 72, 93, 255),
        center_x=540,
        center_y=368,
        max_width=860,
        target_weight=500,
        halo_rgba=(240, 249, 255, 85),
        halo_radius=7,
        letter_spacing=0.4,
    )

    # Act 4 (21.6 s): "Az karmaşa. Daha çok özen." — BELOW BOTTLE y=1430..1580, ink #24485D
    render_text_sprite(
        name="text_act4_tag",
        text="Az karmaşa. Daha çok özen.",
        font_path=italic,
        font_size=50,
        color_rgba=(36, 72, 93, 252),
        center_x=540,
        center_y=1500,
        max_width=850,
        target_weight=430,
        halo_rgba=(240, 249, 255, 95),
        halo_radius=8,
    )


def main() -> None:
    ensure_dir(OUT_DIR)
    prepare_bottle_label()
    prepare_logo()
    prepare_all_text()
    with open(os.path.join(OUT_DIR, "manifest.txt"), "w", encoding="utf-8") as f:
        f.write("ready\n")
    print("[assets] All assets prepared successfully.")


if __name__ == "__main__":
    main()
