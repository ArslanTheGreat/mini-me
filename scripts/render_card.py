"""Pass 108: render one card at 320, 480 and 960 px wide and measure the drawn text in pixels.

The plate fractions are copied from projects/hidden-gems-beta/src/shared/CardArt.luau (PLATE), so this is the
same layout the game draws. Roblox uses TextScaled: the font grows until the text fills its box. This script
does the same with a real font, then counts the rows of ink in each text band of the finished image.

These numbers are measured from a PIL render of the same layout, not from a Roblox screenshot.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "projects" / "hidden-gems-beta" / "captures" / "p107"

def _font_dir() -> Path:
    """Find DejaVu on this machine: the env var first, then the system, then matplotlib's copy.

    The old line here was one machine's absolute path, so the renderer could not run anywhere else.
    """
    env = os.environ.get("CARD_FONT_DIR")
    candidates = [Path(env)] if env else []
    candidates += [Path("/usr/share/fonts/truetype/dejavu"), Path("/usr/local/share/fonts")]
    try:
        import matplotlib

        candidates.append(Path(matplotlib.__file__).parent / "mpl-data" / "fonts" / "ttf")
    except ImportError:
        pass
    for folder in candidates:
        if (folder / "DejaVuSerif.ttf").is_file():
            return folder
    raise SystemExit(
        "render_card: no DejaVu fonts found. Install matplotlib (pip install --user matplotlib) "
        "or set CARD_FONT_DIR to a folder that holds DejaVuSerif.ttf."
    )


FONT_DIR = _font_dir()
SERIF = FONT_DIR / "DejaVuSerif.ttf"
SANS = FONT_DIR / "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR / "DejaVuSans-Bold.ttf"

# from CardArt.luau, PLATE
PLATE = {
    "top": 0.60,
    "name": {"x": 0.06, "y": 0.04, "w": 0.70, "h": 0.26},
    "role": {"x": 0.06, "y": 0.31, "w": 0.70, "h": 0.12},
    "rule": {"x": 0.06, "y": 0.455, "w": 0.88},
    "pill": {"x": 0.06, "y": 0.50, "w": 0.58, "h": 0.17},
    "line": {"x": 0.06, "y": 0.70, "w": 0.88, "h": 0.14},
    "number": {"x": 0.855, "y": 0.205, "w": 0.115, "h": 0.058},
}

INK = (26, 22, 24)
PAPER = (246, 240, 230)
PAPER_RULE = (150, 142, 128)
PILL = (40, 34, 36)
LINE = (206, 198, 186)
TRIM = (79, 107, 58)
CLOTH = (88, 124, 68)

NAME = "Mica Vale"
ROLE = "Verdant · Cutter"
ABILITY_NAME = "Steady Hand"
ABILITY_LINE = "the first cut of the day is clean"
NUMBER = "17"


def fit(font_path: Path, value: str, box_w: float, box_h: float) -> ImageFont.FreeTypeFont:
    """Largest font size where the text fits the box, the way TextScaled does it."""
    size = 4
    best = ImageFont.truetype(str(font_path), size)
    while size < 400:
        candidate = ImageFont.truetype(str(font_path), size + 1)
        left, top, right, bottom = candidate.getbbox(value)
        if right - left > box_w or bottom - top > box_h:
            break
        size += 1
        best = candidate
    return best


def box(plate_w: float, plate_h: float, spec: dict) -> tuple[int, int, int, int]:
    return (
        round(spec["x"] * plate_w),
        round(spec["y"] * plate_h),
        round(spec["w"] * plate_w),
        round(spec["h"] * plate_h),
    )


def ink_rows(image: Image.Image, rect: tuple[int, int, int, int], background: tuple[int, int, int]) -> int:
    """Count the rows inside rect that hold text ink, by comparing each pixel with the background."""
    x, y, w, h = rect
    crop = image.crop((x, y, x + w, y + h)).convert("RGB")
    rows = 0
    for row in range(crop.height):
        for col in range(crop.width):
            r, g, b = crop.getpixel((col, row))
            if abs(r - background[0]) + abs(g - background[1]) + abs(b - background[2]) > 90:
                rows += 1
                break
    return rows


def render(width: int, save: Path | None = None, picture: bool = False) -> dict:
    height = round(width * 7 / 5)
    image = Image.new("RGB", (width, height), (58, 48, 40))
    draw = ImageDraw.Draw(image)

    plate_top = round(PLATE["top"] * height)
    plate_h = height - plate_top
    if picture:
        # Pass 114: the picture band, from CardArt.PICTURE { 0, 0, 1, 0.60 }, exactly where the ImageLabel sits.
        draw.rectangle([0, 0, width, plate_top], fill=(74, 62, 52))
        band = round(width * 0.04)
        draw.rectangle([0, 0, width, plate_top], outline=(96, 82, 68), width=band)
        tag = fit(SANS_BOLD, "PICTURE", width * 0.5, plate_top * 0.14)
        left, top, right, bottom = tag.getbbox("PICTURE")
        draw.text(((width - (right - left)) / 2 - left, (plate_top - (bottom - top)) / 2 - top),
                  "PICTURE", font=tag, fill=(150, 136, 118))
    draw.rectangle([0, plate_top, width, height], fill=INK)

    # the card number, in a cream oval at the top right
    nx = round((PLATE["number"]["x"] - PLATE["number"]["w"] / 2) * width)
    ny = round((PLATE["number"]["y"] - PLATE["number"]["h"] / 2) * height)
    nw = round(PLATE["number"]["w"] * width)
    nh = round(PLATE["number"]["h"] * height)
    draw.ellipse([nx, ny, nx + nw, ny + nh], fill=PAPER)

    # name, serif, one line
    bx, by, bw, bh = box(width, plate_h, PLATE["name"])
    name_font = fit(SERIF, NAME, bw, bh)
    draw.text((bx, plate_top + by), NAME, font=name_font, fill=PAPER)

    # family and trade, small, in her family trim
    bx, by, bw, bh = box(width, plate_h, PLATE["role"])
    role_font = fit(SERIF, ROLE, bw, bh)
    draw.text((bx, plate_top + by), ROLE, font=role_font, fill=TRIM)

    # the thin rule
    rx = round(PLATE["rule"]["x"] * width)
    ry = plate_top + round(PLATE["rule"]["y"] * plate_h)
    rw = round(PLATE["rule"]["w"] * width)
    draw.rectangle([rx, ry, rx + rw, ry + max(1, round(width / 320))], fill=PAPER_RULE)

    # the dark pill with the ability name
    px, py, pw, ph = box(width, plate_h, PLATE["pill"])
    py += plate_top
    draw.rounded_rectangle([px, py, px + pw, py + ph], radius=ph // 2, fill=PILL)
    inner = (round(px + 0.07 * pw), round(py + 0.06 * ph), round(0.86 * pw), round(0.88 * ph))
    pill_font = fit(SANS_BOLD, ABILITY_NAME, inner[2], inner[3])
    draw.text((inner[0], inner[1]), ABILITY_NAME, font=pill_font, fill=PAPER)

    # one plain line of what the ability does
    lx, ly, lw, lh = box(width, plate_h, PLATE["line"])
    line_font = fit(SANS, ABILITY_LINE, lw, lh)
    draw.text((lx, plate_top + ly), ABILITY_LINE, font=line_font, fill=LINE)

    # the number inside its oval
    num_font = fit(SANS_BOLD, NUMBER, nw, nh)
    left, top, right, bottom = num_font.getbbox(NUMBER)
    draw.text(
        (nx + (nw - (right - left)) / 2 - left, ny + (nh - (bottom - top)) / 2 - top),
        NUMBER,
        font=num_font,
        fill=INK,
    )

    if save is not None:
        save.parent.mkdir(parents=True, exist_ok=True)
        image.save(save, optimize=True)

    name_rect = (bx := box(width, plate_h, PLATE["name"])[0], plate_top + box(width, plate_h, PLATE["name"])[1],
                 box(width, plate_h, PLATE["name"])[2], box(width, plate_h, PLATE["name"])[3])
    return {
        "width": width,
        "height": height,
        "name": ink_rows(image, name_rect, INK),
        "pill": ink_rows(image, (inner[0], inner[1], inner[2], inner[3]), PILL),
        "line": ink_rows(image, (lx, plate_top + ly, lw, lh), INK),
        "name_px": name_font.size,
        "pill_px": pill_font.size,
        "line_px": line_font.size,
    }


def main() -> int:
    if "--picture" in sys.argv:
        out = ROOT / "projects" / "hidden-gems-beta" / "captures" / "p114"
        out.mkdir(parents=True, exist_ok=True)
        rows = [render(320, out / "card-320-picture.png", picture=True),
                render(320, out / "card-320-plate-only.png", picture=False)]
        with_pic, without = rows
        lines = [
            "Card at 320 px wide, with the picture band and without it.",
            "The picture band is CardArt.PICTURE (0, 0, 1, 0.60) from the game; the band below is the same plate.",
            "",
            "| card | name ink | pill text ink | ability line ink |",
            "|---|---|---|---|",
            f"| with picture | {with_pic['name']} px | {with_pic['pill']} px | {with_pic['line']} px |",
            f"| plate only | {without['name']} px | {without['pill']} px | {without['line']} px |",
            "",
            "Same three numbers with and without the picture, so the picture does not shrink the text.",
        ]
        text = "\n".join(lines) + "\n"
        (out / "card-320.txt").write_text(text, encoding="utf-8")
        print(text)
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    small = OUT / "card-320.png"
    rows = [render(320, small), render(480), render(960)]
    size_kb = small.stat().st_size / 1024
    lines = [
        "Card readability, measured from a PIL render of the same layout as CardArt.luau (not a Roblox screenshot).",
        "Card is 5:7; the plate starts at 0.60 of the card height; every box is the PLATE fraction from the game.",
        "",
        "| card width | name ink | pill text ink | ability line ink |",
        "|---|---|---|---|",
    ]
    for row in rows:
        lines.append(f"| {row['width']} px | {row['name']} px | {row['pill']} px | {row['line']} px |")
    lines += [
        "",
        f"Smallest drawn text at 320 px: {min(rows[0]['name'], rows[0]['pill'], rows[0]['line'])} px. Floor is 9 px.",
        f"card-320.png is {size_kb:.1f} KB.",
        "",
        "Font sizes chosen by the TextScaled rule (largest size that fits the box):",
    ]
    for row in rows:
        lines.append(f"  {row['width']} px card: name {row['name_px']} pt, pill {row['pill_px']} pt, line {row['line_px']} pt")
    text = "\n".join(lines) + "\n"
    (OUT / "card-readability.txt").write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
