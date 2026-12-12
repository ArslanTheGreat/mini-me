"""Put the five pickaxe silhouettes side by side at thumbnail size, and measure how alike they are.

Two tiers pass the research test when their black shapes differ at thumbnail size. This sheet is
the proof: the five alpha renders from `pickaxe.py`, each 110 px tall, on a real busy background
(a still from the map), with a label under each. It also prints the pairwise overlap of the black
masks; the highest pair is the one to change.

Run: python3 tools/blender/silhouette_sheet.py
"""
from __future__ import annotations

import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TIERS = os.path.join(ROOT, "projects", "hidden-gems", "assets", "pickaxes", "tiers")
BACKGROUND = os.path.join(ROOT, "captures", "p135", "w02-terrace.jpg")
ORDER = ("starter", "steel", "titanium", "obsidian", "void")

HEIGHT = 110          # thumbnail height, the size the eye reads at a distance
PAD = 26


def load_mask(key: str) -> Image.Image:
    path = os.path.join(TIERS, f"render-{key}-silhouette-alpha.png")
    image = Image.open(path).convert("RGBA")
    alpha = image.getchannel("A")
    box = alpha.getbbox()
    if box:
        image = image.crop(box)
    scale = HEIGHT / image.height
    size = (max(1, int(image.width * scale)), HEIGHT)
    return image.resize(size, Image.LANCZOS)


def iou(a: Image.Image, b: Image.Image) -> float:
    """Overlap of the two shapes, each fitted into the same box, so scale alone does not decide."""
    w, h = max(a.width, b.width), max(a.height, b.height)
    ma = Image.new("L", (w, h), 0)
    mb = Image.new("L", (w, h), 0)
    ma.paste(a.getchannel("A"), (0, 0))
    mb.paste(b.getchannel("A"), (0, 0))
    pa, pb = ma.load(), mb.load()
    both = union = 0
    for y in range(h):
        for x in range(w):
            u = pa[x, y] > 40 or pb[x, y] > 40
            if u:
                union += 1
                if pa[x, y] > 40 and pb[x, y] > 40:
                    both += 1
    return both / union if union else 1.0


def main() -> None:
    masks = {key: load_mask(key) for key in ORDER}
    sheet_w = sum(m.width for m in masks.values()) + PAD * (len(ORDER) + 1)
    sheet_h = HEIGHT + 96
    background = Image.open(BACKGROUND).convert("RGB")
    scale = max(sheet_w / background.width, sheet_h / background.height)
    background = background.resize((int(background.width * scale) + 1, int(background.height * scale) + 1))

    left = (background.width - sheet_w) // 2
    top = (background.height - sheet_h) // 2
    sheet = background.crop((left, top, left + sheet_w, top + sheet_h)).copy()
    # dim it a little, so the black shapes are read against the world, not lost in a bright patch
    sheet = Image.blend(sheet, Image.new("RGB", sheet.size, (0, 0, 0)), 0.18)

    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
        small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
    except OSError:
        font = small = ImageFont.load_default()

    x = PAD
    for key in ORDER:
        mask = masks[key]
        y = (HEIGHT - mask.height) // 2 + 8
        sheet.paste(mask, (x, y), mask)
        draw.text((x, HEIGHT + 16), key, font=font, fill=(245, 240, 230))
        draw.text((x, HEIGHT + 40), f"{mask.width}x{mask.height}", font=small, fill=(210, 205, 195))
        x += mask.width + PAD

    out = os.path.join(TIERS, "silhouette-sheet.png")
    sheet.save(out)
    print(f"sheet: {out} ({sheet.width}x{sheet.height})")

    pairs = []
    for i, a in enumerate(ORDER):
        for b in ORDER[i + 1:]:
            pairs.append((iou(masks[a], masks[b]), a, b))
    pairs.sort(reverse=True)
    print("pairwise overlap, highest first:")
    for score, a, b in pairs:
        print(f"  {a:9s} {b:9s} {score:.3f}")
    closest = pairs[0]
    print(f"closest pair: {closest[1]} and {closest[2]} at {closest[0]:.3f}")


if __name__ == "__main__":
    main()
