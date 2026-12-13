#!/usr/bin/env python3
"""Builds the port's app icon, launcher brand mark and launcher cover from the project's own logo.

usage: python packaging/art/make_art.py [--preview OUT.png]

Source: docs/images/logo.jpeg (the project's own logo; no game content is read).
Writes, next to this script:
  icon.ico                             app icon embedded in the executable (16-256 px)
  launcher/assets/psxrecomp.png        the same icon as a PNG, used for the game window's title bar
  launcher/assets/img/brand_game.tga   the launcher's top-left mark
  cover.png                            the launcher's cover
Needs Pillow.
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
LOGO = os.path.join(ROOT, "docs", "images", "logo.jpeg")
S = 1024

# Square crops of Hugo's face in the 1152x864 logo: tight for small sizes, looser for large ones.
FACE_TIGHT = (395, 265, 735, 605)
FACE_LOOSE = (310, 180, 820, 690)
ORANGE_HI, ORANGE_LO = (255, 200, 96), (150, 62, 14)


def rounded_mask(size, radius, inset=0):
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).rounded_rectangle((inset, inset, size - 1 - inset, size - 1 - inset), radius=radius, fill=255)
    return m


def vgradient(size, top, bottom):
    g = Image.new("RGB", (1, 256))
    for y in range(256):
        t = y / 255
        g.putpixel((0, y), tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return g.resize((size, size), Image.BICUBIC)


def icon(crop):
    """Hugo's face on the logo's cracked-glass ground, in a rounded tile with an orange rim."""
    logo = Image.open(LOGO).convert("RGB")
    face = logo.crop(crop).resize((S, S), Image.LANCZOS)
    face = ImageEnhance.Contrast(ImageEnhance.Color(face).enhance(1.15)).enhance(1.08)
    radius, rim = 230, 44
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 120), (0, 0), rounded_mask(S, radius, 20).filter(ImageFilter.GaussianBlur(18)))
    out = Image.alpha_composite(out, shadow)
    tile = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    tile.paste(vgradient(S, ORANGE_HI, ORANGE_LO), (0, 0), rounded_mask(S, radius, 12))
    inner = rounded_mask(S, radius - rim, 12 + rim)
    tile.paste(face, (0, 0), inner)
    sheen = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(sheen).polygon([(0, 0), (S, 0), (S, 250), (0, 430)], fill=(255, 255, 255, 34))
    tile = Image.alpha_composite(tile, Image.composite(sheen, Image.new("RGBA", (S, S)), inner))
    line = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(line).rounded_rectangle((12 + rim, 12 + rim, S - 13 - rim, S - 13 - rim),
                                          radius=radius - rim, outline=(70, 28, 6, 255), width=10)
    tile = Image.alpha_composite(tile, line)
    return Image.alpha_composite(out, tile)


def downscale(img, px):
    cur = img
    while cur.width // 2 >= px:
        cur = cur.resize((cur.width // 2, cur.height // 2), Image.LANCZOS)
    return cur.resize((px, px), Image.LANCZOS)


def build_sizes():
    tight, loose = icon(FACE_TIGHT), icon(FACE_LOOSE)
    return {px: downscale(tight if px <= 48 else loose, px) for px in (16, 24, 32, 48, 64, 128, 256)}


def write_outputs():
    sizes = build_sizes()
    ico = [16, 24, 32, 48, 64, 128, 256]
    sizes[256].save(os.path.join(HERE, "icon.ico"), sizes=[(s, s) for s in ico],
                    append_images=[sizes[s] for s in ico if s != 256])
    assets = os.path.join(HERE, "launcher", "assets")
    os.makedirs(os.path.join(assets, "img"), exist_ok=True)
    sizes[256].save(os.path.join(assets, "psxrecomp.png"))
    sizes[128].save(os.path.join(assets, "img", "brand_game.tga"))
    Image.open(LOGO).convert("RGB").resize((768, 576), Image.LANCZOS).save(os.path.join(HERE, "cover.png"))


def preview(out):
    sizes = build_sizes()
    sheet = Image.new("RGB", (640, 300))
    for i, bg in enumerate(((32, 32, 32), (240, 240, 240))):
        sheet.paste(bg, (0, i * 150, 640, i * 150 + 150))
        x = 20
        for px in (128, 64, 48, 32, 24, 16):
            im = sizes[px]
            sheet.paste(im, (x, i * 150 + 75 - px // 2), im)
            x += px + 40
    sheet.save(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview")
    a = ap.parse_args()
    preview(a.preview) if a.preview else write_outputs()
