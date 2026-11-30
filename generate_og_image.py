#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenerate the 1200x630 Facebook share image with a factory photo background.

Run: python generate_og_image.py
To use a different photo, change SOURCE_PHOTO and rerun; the cover crop,
overlay and all text are regenerated automatically.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except ImportError:
    pass

BASE = Path(__file__).resolve().parent
OUT = BASE / "assets" / "og-image.png"
BACKGROUND = BASE / "assets" / "background.jpg"
SOURCE_PHOTO = Path("E:/工厂短视频/IMG_0011.HEIC")
W, H = 1200, 630

BOLD = "C:/Windows/Fonts/msyhbd.ttc"
REGULAR = "C:/Windows/Fonts/msyh.ttc"

TITLE = "Woven Bags | FIBC Bulk Bags | Blow-Molded Drums"
SUBTITLE = "Direct manufacturer, custom solutions"
CATEGORIES = [
    ("1  Woven Bags", "Standard, laminated, printed, food-grade, hazardous chemicals"),
    ("2  FIBC Bulk Bags", "Standard, food-grade, new energy, export, hazardous chemicals"),
    ("3  Blow-Molded Drums", "Chemical, food-grade, hazardous chemicals"),
]
FOOTER = "www.xitaoyqh.com"

WHITE = "#ffffff"
PALE_GREEN = "#b8ead8"
SOFT_WHITE = "#e8ede9"

INNER = Image.new("RGBA", (W, H))
LEFT, RIGHT = 168, 96
for x in range(W):
    if x < W // 2:
        alpha = int(LEFT + (RIGHT - LEFT) * (x / (W / 2)))
    else:
        alpha = RIGHT
    for y in range(H):
        INNER.putpixel((x, y), (6, 32, 26, alpha))


def prepare_background():
    if SOURCE_PHOTO.exists():
        photo = Image.open(SOURCE_PHOTO).convert("RGB")
        w, h = photo.size
        ratio = W / H
        if w / h > ratio:
            nw = int(h * ratio)
            x = (w - nw) // 2
            photo = photo.crop((x, 0, x + nw, h))
        else:
            nh = int(w / ratio)
            y = (h - nh) // 2
            photo = photo.crop((0, y, w, y + nh))
        photo = photo.resize((W, H), Image.LANCZOS)
        photo.save(BACKGROUND, "JPEG", quality=92)
    return Image.open(BACKGROUND).convert("RGB")


def fit_font(text, path, max_size, max_width):
    size = max_size
    while size > 12:
        font = ImageFont.truetype(path, size)
        if font.getlength(text) <= max_width:
            return font
        size -= 2
    return ImageFont.truetype(path, 12)


img = prepare_background().convert("RGBA")
img = Image.alpha_composite(img, INNER)
d = ImageDraw.Draw(img)

d.rectangle([0, 0, W, 12], fill="#0f6e56")

d.rounded_rectangle([88, 62, 152, 126], radius=16, fill="#0f6e56")
d.ellipse([110, 84, 130, 104], fill="#ffffff")

font_title = fit_font(TITLE, BOLD, 58, 1024)
d.text((88, 150), TITLE, font=font_title, fill=WHITE)

font_sub = fit_font(SUBTITLE, REGULAR, 30, 1024)
d.text((90, 240), SUBTITLE, font=font_sub, fill=WHITE)

font_name = ImageFont.truetype(BOLD, 26)
y = 318
for name, detail in CATEGORIES:
    name_font = fit_font(name, BOLD, 26, 265)
    d.text((90, y), name, font=name_font, fill=WHITE)
    detail_font = fit_font(detail, REGULAR, 25, 742)
    d.text((370, y + 2), detail, font=detail_font, fill=SOFT_WHITE)
    y += 54

d.line([88, 522, 1112, 522], fill="#8aa79b", width=2)
font_footer = ImageFont.truetype(REGULAR, 24)
d.text((88, 550), FOOTER, font=font_footer, fill=PALE_GREEN)

OUT.parent.mkdir(parents=True, exist_ok=True)
img.convert("RGB").save(OUT, "PNG", optimize=True)
print(f"Generated {OUT} ({W}x{H})")
