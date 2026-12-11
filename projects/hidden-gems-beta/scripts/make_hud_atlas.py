"""Pass 108: draw the four HUD currency icons into one atlas.

The HUD shows a currency as an icon plus a number. The icons live in one small PNG so the game needs one
upload, not four. Until that upload happens the client points at a Roblox placeholder texture and reads the
rects from the manifest this script writes.

Run: python3 scripts/make_hud_atlas.py
"""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets" / "hud"
ICON = 32
ORDER = ("gem", "shard", "lumen", "glimmer")
COLOURS = {
    "gem": (150, 120, 190),
    "shard": (186, 146, 84),
    "lumen": (210, 190, 120),
    "glimmer": (120, 170, 180),
}


def lighten(rgb: tuple[int, int, int], amount: int) -> tuple[int, int, int, int]:
    return tuple(min(255, c + amount) for c in rgb) + (255,)  # type: ignore[return-value]


def darken(rgb: tuple[int, int, int], amount: int) -> tuple[int, int, int, int]:
    return tuple(max(0, c - amount) for c in rgb) + (255,)  # type: ignore[return-value]


def draw_gem(d: ImageDraw.ImageDraw, box: tuple[int, int]) -> None:
    x, y = box
    base = COLOURS["gem"]
    d.polygon([(x + 16, y + 3), (x + 28, y + 13), (x + 16, y + 29), (x + 4, y + 13)], fill=base + (255,))
    d.polygon([(x + 16, y + 3), (x + 28, y + 13), (x + 16, y + 13)], fill=lighten(base, 40))
    d.polygon([(x + 16, y + 13), (x + 16, y + 29), (x + 4, y + 13)], fill=darken(base, 30))


def draw_shard(d: ImageDraw.ImageDraw, box: tuple[int, int]) -> None:
    x, y = box
    base = COLOURS["shard"]
    d.polygon([(x + 17, y + 2), (x + 27, y + 12), (x + 20, y + 30), (x + 9, y + 20)], fill=base + (255,))
    d.polygon([(x + 17, y + 2), (x + 27, y + 12), (x + 20, y + 16)], fill=lighten(base, 45))


def draw_lumen(d: ImageDraw.ImageDraw, box: tuple[int, int]) -> None:
    x, y = box
    base = COLOURS["lumen"]
    d.ellipse([x + 8, y + 8, x + 24, y + 24], fill=base + (255,))
    d.ellipse([x + 12, y + 11, x + 19, y + 18], fill=lighten(base, 55))
    for dx, dy in ((16, 2), (16, 30), (2, 16), (30, 16)):
        d.line([(x + 16, y + 16), (x + dx, y + dy)], fill=lighten(base, 25), width=2)


def draw_glimmer(d: ImageDraw.ImageDraw, box: tuple[int, int]) -> None:
    x, y = box
    base = COLOURS["glimmer"]
    d.polygon(
        [(x + 16, y + 2), (x + 20, y + 12), (x + 30, y + 16), (x + 20, y + 20),
         (x + 16, y + 30), (x + 12, y + 20), (x + 2, y + 16), (x + 12, y + 12)],
        fill=base + (255,),
    )
    d.ellipse([x + 13, y + 13, x + 19, y + 19], fill=lighten(base, 60))


DRAW = {"gem": draw_gem, "shard": draw_shard, "lumen": draw_lumen, "glimmer": draw_glimmer}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    atlas = Image.new("RGBA", (ICON * len(ORDER), ICON), (0, 0, 0, 0))
    d = ImageDraw.Draw(atlas)
    icons: dict[str, dict[str, int]] = {}
    for i, name in enumerate(ORDER):
        box = (i * ICON, 0)
        DRAW[name](d, box)
        icons[name] = {"x": box[0], "y": box[1], "w": ICON, "h": ICON}
    path = OUT / "currency-atlas.png"
    atlas.save(path)
    manifest = {"image": "assets/hud/currency-atlas.png", "width": atlas.width, "height": atlas.height, "icons": icons}
    (OUT / "currency-atlas.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"atlas {atlas.width}x{atlas.height} -> {path.relative_to(HERE.parent)}")
    for name in ORDER:
        r = icons[name]
        print(f"  {name:8s} rect {r['x']},{r['y']} {r['w']}x{r['h']}")


if __name__ == "__main__":
    main()
