#!/usr/bin/env python3
"""Build hidden-gems-concept-teaser.gif from the checked-in concept stills.

Optional: this is a documentation/art tool, not part of the game build. It needs
Pillow (``python -m pip install pillow``). The GIF is deliberately small and
carries a "CONCEPT ART · NOT GAMEPLAY" label.

    python make_teaser.py
    TEASER_FONT=/path/to/Outfit.ttf python make_teaser.py
"""

from __future__ import annotations

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ART = Path(__file__).resolve().parent
W, H = 480, 270
FONT = os.environ.get("TEASER_FONT", "/tmp/Outfit.ttf")


def font(size: int):
    path = Path(FONT)
    return ImageFont.truetype(str(path), size) if path.is_file() else ImageFont.load_default(size=size)


TITLE = font(26)
SUB = font(13)
LABEL = font(17)
SMALL = font(10)

SCENES = [
    ("mica-mining-key-art.jpg", "MICA MINES THE SEAM", "original key art", True),
    ("mica-portrait.jpg", "MICA", "common · 1.25x power", False),
    ("sable-portrait.jpg", "SABLE", "rare · 1.6x power", False),
    ("cinder-portrait.jpg", "CINDER", "epic · 2.1x power", False),
    ("halcyon-portrait.jpg", "HALCYON", "legendary · 3.0x power", False),
]


def cover(img: Image.Image, zoom: float = 1.0) -> Image.Image:
    img = ImageOps.fit(img, (W, H), method=Image.LANCZOS, centering=(0.5, 0.42))
    if zoom == 1.0:
        return img
    w, h = int(W * zoom), int(H * zoom)
    img = img.resize((w, h), Image.LANCZOS)
    return img.crop(((w - W) // 2, int((h - H) * 0.42), (w - W) // 2 + W, int((h - H) * 0.42) + H))


def card(img: Image.Image, zoom: float = 1.0) -> Image.Image:
    background = cover(img).filter(ImageFilter.GaussianBlur(24))
    background = Image.eval(background, lambda value: int(value * 0.42))
    fg = ImageOps.contain(img, (H, H), method=Image.LANCZOS)
    if zoom != 1.0:
        fg = fg.resize((int(fg.width * zoom), int(fg.height * zoom)), Image.LANCZOS)
    left, top = (W - fg.width) // 2, (H - fg.height) // 2
    background.paste(fg, (left, top))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).rounded_rectangle(
        (left - 2, top - 2, left + fg.width + 2, top + fg.height + 2),
        10,
        outline=(116, 236, 214, 95),
        width=2,
    )
    return Image.alpha_composite(background.convert("RGBA"), glow).convert("RGB")


def decorate(frame: Image.Image, name: str, sub: str, idx: int) -> Image.Image:
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    d.rectangle((0, 0, W, 46), fill=(7, 12, 20, 120))
    d.rectangle((0, H - 42, W, H), fill=(7, 12, 20, 190))
    d.rectangle((0, H - 3, W, H), fill=(116, 236, 214, 220))
    d.text((18, 8), "HIDDEN GEMS", font=TITLE, fill=(4, 10, 16, 110))
    d.text((17, 7), "HIDDEN GEMS", font=TITLE, fill=(244, 252, 255, 255))
    index = f"{idx:02d} / 05"
    d.text((W - 18 - d.textlength(index, font=SMALL), 16), index, font=SMALL, fill=(170, 208, 218, 255))
    d.text((18, H - 33), name, font=LABEL, fill=(244, 252, 255, 255))
    d.text(
        (18 + d.textlength(name, font=LABEL) + 10, H - 30),
        sub,
        font=SUB,
        fill=(157, 232, 218, 255),
    )
    note = "CONCEPT ART · NOT GAMEPLAY"
    d.text((W - 18 - d.textlength(note, font=SMALL), H - 18), note, font=SMALL, fill=(255, 213, 146, 255))
    return Image.alpha_composite(frame.convert("RGBA"), overlay).convert("RGB")


frames: list[Image.Image] = []
for i, (path, name, sub, hero) in enumerate(SCENES, 1):
    source = Image.open(ART / path).convert("RGB")
    for j in range(6):
        zoom = 1.0 + (0.035 * j / 5 if hero else 0.018 * j / 5)
        frame = cover(source, zoom) if hero else card(source, zoom)
        frames.append(decorate(frame, name, sub, i))
    if i < len(SCENES):
        last = cover(source, 1.035) if hero else card(source, 1.018)
        dark = Image.new("RGB", (W, H), (4, 8, 14))
        for k in range(1, 3):
            frames.append(decorate(Image.blend(last, dark, k / 3), name, sub, i))
        next_source = Image.open(ART / SCENES[i][0]).convert("RGB")
        next_frame = cover(next_source, 1.0) if SCENES[i][3] else card(next_source, 1.0)
        for k in range(1, 3):
            frames.append(decorate(Image.blend(dark, next_frame, k / 3), SCENES[i][1], SCENES[i][2], i + 1))

out = ART / "hidden-gems-concept-teaser.gif"
frames[0].save(out, save_all=True, append_images=frames[1:], duration=110, loop=0, optimize=True)
# GIF optimization can merge identical frames; report what the saved file actually contains.
with Image.open(out) as saved:
    print(out, out.stat().st_size, "bytes", saved.n_frames, "displayed frames")
# Keep the README poster and thumbnails reproducible from the same stills.
with Image.open(out) as teaser:
    teaser.seek(0)
    teaser.convert("RGB").save(ART / "concept-teaser-poster.jpg", quality=90, optimize=True)
for name in ("mica", "sable", "cinder", "halcyon"):
    with Image.open(ART / f"{name}-portrait.jpg") as portrait:
        thumb = portrait.convert("RGB")
        thumb.thumbnail((256, 256), Image.LANCZOS)
        thumb.save(ART / f"{name}-portrait-thumb.jpg", quality=82, optimize=True)
print("poster and portrait thumbnails refreshed")
