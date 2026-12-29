#!/usr/bin/env python3
"""Generate the app icons (light ceramic + coral accent) for Kairos.

Requires only Pillow. Outputs:
  www/icon-192.png, www/icon-512.png, www/apple-touch-icon.png
  assets/icon-only.png (1024), assets/icon-foreground.png (1024, transparent)
  assets/splash.png (2732)
"""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WWW = os.path.join(ROOT, "www")
ASSETS = os.path.join(ROOT, "assets")
os.makedirs(WWW, exist_ok=True)
os.makedirs(ASSETS, exist_ok=True)

BG = (231, 236, 242)            # #e7ecf2
CARD = (237, 241, 246)          # #edf1f6
WELL = (227, 233, 240)          # #e3e9f0
ACCENT = (232, 107, 76)         # #e86b4c
DOT = (154, 167, 181)           # #9aa7b5
SHADOW_DARK = (150, 165, 184)   # #96a5b8


def rgba(c, a):
    return (c[0], c[1], c[2], a)


def rrect_mask(size, box, radius, scale):
    """L-mode mask with an anti-aliased rounded rectangle (box in 512-space)."""
    m = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(m)
    x0, y0, x1, y1 = [v * scale for v in box]
    d.rounded_rectangle((x0, y0, x1, y1), radius=radius * scale, fill=255)
    return m


def draw_motif(img, k, s=1.0, with_bg=True):
    """Draw the ceramic calendar motif onto img (size = 512*k).

    s scales the motif around the canvas centre (used for adaptive foreground).
    Coordinates below are in a 512x512 design space.
    """
    size = 512 * k
    cx = cy = 256.0

    def P(x, y):
        return ((cx + (x - cx) * s) * k, (cy + (y - cy) * s) * k)

    def B(x0, y0, x1, y1):
        a = P(x0, y0)
        b = P(x1, y1)
        return (a[0], a[1], b[0], b[1])

    def R(v):
        return v * s * k

    base = Image.new("RGBA", (size, size), BG + (255,) if with_bg else (0, 0, 0, 0))

    # --- card drop shadows (dark bottom-right, light top-left, neumorphic) ---
    shadow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle(
        tuple(v + o for v, o in zip(B(96, 100, 416, 412), (R(13), R(15), R(13), R(15)))),
        radius=R(76), fill=rgba(SHADOW_DARK, 120),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(R(14)))
    base = Image.alpha_composite(base, shadow)

    light = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ld = ImageDraw.Draw(light)
    ld.rounded_rectangle(
        tuple(v - o for v, o in zip(B(96, 100, 416, 412), (R(10), R(10), R(10), R(10)))),
        radius=R(76), fill=(255, 255, 255, 245),
    )
    light = light.filter(ImageFilter.GaussianBlur(R(13)))
    base = Image.alpha_composite(base, light)

    d = ImageDraw.Draw(base)
    d.rounded_rectangle(B(96, 100, 416, 412), radius=R(76), fill=CARD + (255,))

    # --- coral binder rings ---
    ring_shadow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    rs = ImageDraw.Draw(ring_shadow)
    for x0 in (166, 318):
        rs.rounded_rectangle(B(x0, 62, x0 + 28, 150), radius=R(14), fill=rgba((150, 62, 40), 120))
    ring_shadow = ring_shadow.filter(ImageFilter.GaussianBlur(R(4)))
    base = Image.alpha_composite(base, ring_shadow)
    d = ImageDraw.Draw(base)
    for x0 in (166, 318):
        d.rounded_rectangle(B(x0, 62, x0 + 28, 150), radius=R(14), fill=ACCENT + (255,))

    # --- recessed well ---
    well_box = B(132, 186, 380, 378)
    well_r = R(46)
    well_mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(well_mask).rounded_rectangle(well_box, radius=well_r, fill=255)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle(well_box, radius=well_r, fill=WELL + (255,))

    # inset shadow crescents clipped to the well
    def crescent(dx, dy, color, blur):
        shifted = Image.new("L", (size, size), 0)
        ImageDraw.Draw(shifted).rounded_rectangle(
            tuple(v + o for v, o in zip(well_box, (dx * s * k, dy * s * k, dx * s * k, dy * s * k))),
            radius=well_r, fill=255,
        )
        m = ImageChops.subtract(well_mask, shifted).filter(ImageFilter.GaussianBlur(R(blur)))
        m = ImageChops.multiply(m, well_mask)
        lay = Image.new("RGBA", (size, size), rgba(color, 255))
        lay.putalpha(m.point(lambda v: int(v * (color[3] / 255.0))))
        return lay

    base = Image.alpha_composite(base, crescent(9, 10, rgba(SHADOW_DARK, 150), 6))
    base = Image.alpha_composite(base, crescent(-9, -10, rgba((255, 255, 255), 240), 6))

    # --- dot grid ---
    d = ImageDraw.Draw(base)
    for r_i, cy0 in enumerate((246, 282, 318)):
        for c_i in range(7):
            if r_i == 1 and c_i == 4:
                continue  # active key slot
            px, py = P(154 + 34 * c_i, cy0)
            rr = R(8)
            d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=DOT + (255,))

    # --- active coral key ---
    key_box = B(269, 261, 311, 303)
    key_shadow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(key_shadow).rounded_rectangle(
        tuple(v + o for v, o in zip(key_box, (R(4), R(5), R(4), R(5)))),
        radius=R(15), fill=rgba((160, 70, 45), 110),
    )
    key_shadow = key_shadow.filter(ImageFilter.GaussianBlur(R(5)))
    base = Image.alpha_composite(base, key_shadow)

    d = ImageDraw.Draw(base)
    d.rounded_rectangle(key_box, radius=R(15), fill=ACCENT + (255,))
    # soft top-left highlight on the key
    hl = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(hl).rounded_rectangle(
        tuple(v + o for v, o in zip(key_box, (R(3), R(3), R(3), R(3)))),
        radius=R(13), fill=(255, 255, 255, 46),
    )
    base = Image.alpha_composite(base, hl)
    return base


def master_icon(with_bg=True, s=1.0, bg=None):
    k = 4  # 2048 -> 1024 downsample for crisp edges
    img = draw_motif(None, k, s=s, with_bg=with_bg)
    if bg is not None and with_bg:
        pass
    return img.resize((1024, 1024), Image.LANCZOS)


def make_splash(icon, w, h):
    """Solid ceramic background with the icon centred (seamless: same bg)."""
    im = Image.new("RGB", (w, h), BG)
    side = int(min(w, h) * 0.34)
    ic = icon.resize((side, side), Image.LANCZOS)
    im.paste(ic.convert("RGB"), ((w - side) // 2, (h - side) // 2))
    return im


def main():
    icon = master_icon(True, 1.0)
    fg = master_icon(False, 0.72)

    icon.convert("RGB").save(os.path.join(ASSETS, "icon-only.png"))
    fg.save(os.path.join(ASSETS, "icon-foreground.png"))
    icon.convert("RGB").save(os.path.join(ASSETS, "icon-1024.png"))

    icon.convert("RGB").resize((512, 512), Image.LANCZOS).save(os.path.join(WWW, "icon-512.png"))
    icon.convert("RGB").resize((192, 192), Image.LANCZOS).save(os.path.join(WWW, "icon-192.png"))
    icon.convert("RGB").resize((180, 180), Image.LANCZOS).save(os.path.join(WWW, "apple-touch-icon.png"))

    make_splash(icon, 2732, 2732).save(os.path.join(ASSETS, "splash.png"))
    print("icons written")


if __name__ == "__main__":
    main()
