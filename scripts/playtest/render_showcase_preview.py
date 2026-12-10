#!/usr/bin/env python3
"""Offline design preview of the rare-vein reveal.

This is not an in-game capture. It draws the same composition, timings and palette as
``src/client/RarityReveal.luau`` and reads the colours from ``src/shared/Showcase.luau``
through the Luau binary, so a palette edit updates the preview on the next run. An
in-game capture still needs Studio and the MCP bridge.

    python3 scripts/playtest/render_showcase_preview.py --out projects/hidden-gems/captures/showcase

Outputs four stills and one MP4 timeline (4.6 s, 30 fps).
"""

from __future__ import annotations

import argparse
import functools
import json
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FONT_DIR = ROOT / ".tools" / "sysroot" / "usr" / "share" / "fonts" / "truetype" / "dejavu"

WIDTH, HEIGHT = 720, 1280
FPS = 30
DURATION = 4.6
BURST_AT = 1.35
CONTINUE_AT = 1.9

INK = (8, 10, 18)
WHITE = (242, 248, 252)
MUTED = (176, 194, 210)


def ease_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


@functools.lru_cache(maxsize=64)
def font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(str(FONT_DIR / name), size)


def load_palette() -> dict:
    result = subprocess.run(
        [str(ROOT / ".tools" / "luau"), "scripts/playtest/showcase_dump.luau"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
    )
    if result.returncode != 0:
        raise SystemExit(f"showcase dump failed: {result.stderr.strip()}")
    tiers: dict[str, dict] = {}
    zones: dict[str, dict] = {}
    for line in result.stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        item = json.loads(line)
        if item.get("kind") == "tier":
            tiers[item["id"]] = item
        elif item.get("kind") == "zone":
            zones[item["id"]] = item
    if "legendary" not in tiers:
        raise SystemExit("showcase dump had no legendary tier")
    return {"tiers": tiers, "zones": zones}


def group_int(value: float) -> str:
    text = str(int(max(0, value) + 0.5))
    out = []
    for index, char in enumerate(reversed(text)):
        if index and index % 3 == 0:
            out.append(" ")
        out.append(char)
    return "".join(reversed(out))


def odds_text(value: float) -> str:
    if value < 10:
        return f"1 IN {value:.1f}"
    return "1 IN " + group_int(value)


def rgba(color: tuple[int, int, int], alpha: float) -> tuple[int, int, int, int]:
    return (color[0], color[1], color[2], int(max(0, min(1, alpha)) * 255))


def glow(base: Image.Image, center: tuple[float, float], radius: float, color, alpha: float) -> None:
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    x, y = center
    draw.ellipse([x - radius, y - radius, x + radius, y + radius], fill=rgba(color, alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(radius * 0.45))
    base.alpha_composite(layer)


@functools.lru_cache(maxsize=8)
def base_background(color: tuple[int, int, int]) -> Image.Image:
    image = Image.new("RGBA", (WIDTH, HEIGHT), INK + (255,))
    draw = ImageDraw.Draw(image)
    for y in range(HEIGHT):
        t = y / HEIGHT
        draw.line([(0, y), (WIDTH, y)], fill=(int(6 + 10 * t), int(8 + 12 * t), int(16 + 20 * t)))
    glow(image, (WIDTH / 2, HEIGHT * 0.40), 300, color, 0.22)
    glow(image, (WIDTH / 2, HEIGHT * 0.40), 120, color, 0.30)
    return image


def draw_beam(image: Image.Image, color, strength: float) -> None:
    layer = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    half = 54
    for y in range(0, HEIGHT):
        t = y / HEIGHT
        fade = max(0.0, 1 - abs(t - 0.35) / 0.55)
        draw.line(
            [(WIDTH / 2 - half, y), (WIDTH / 2 + half, y)],
            fill=rgba(color, 0.16 * strength * fade),
        )
    image.alpha_composite(layer)


def draw_rays(image: Image.Image, color, spin: float, strength: float) -> None:
    layer = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    cx, cy = WIDTH / 2, HEIGHT * 0.40
    for index in range(10):
        angle = math.radians(index * 36 + spin)
        half_width = math.radians(1.7)
        inner = 95
        outer = 620
        points = []
        for sign in (1, -1):
            points.append(
                (
                    cx + math.cos(angle + half_width * sign) * outer,
                    cy + math.sin(angle + half_width * sign) * outer,
                )
            )
        points.append((cx + math.cos(angle) * inner, cy + math.sin(angle) * inner))
        draw.polygon(points, fill=rgba(color, 0.10 * strength))
    layer = layer.filter(ImageFilter.GaussianBlur(6))
    image.alpha_composite(layer)


def draw_orb(image: Image.Image, color, scale: float, glyph: str, glyph_alpha: float) -> None:
    layer = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    cx, cy = WIDTH / 2, HEIGHT * 0.40
    radius = 96 * scale
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=rgba(INK, 0.55))
    for width, alpha in ((10, 0.18), (5, 0.32), (2, 0.9)):
        draw.ellipse(
            [cx - radius, cy - radius, cx + radius, cy + radius],
            outline=rgba(color, alpha),
            width=width,
        )
    if glyph_alpha > 0:
        draw.text(
            (cx, cy - 4),
            glyph,
            font=font(int(66 * scale)),
            fill=rgba(color, glyph_alpha),
            anchor="mm",
        )
    image.alpha_composite(layer)


def draw_sparks(image: Image.Image, color, age: float) -> None:
    if age <= 0 or age > 0.9:
        return
    t = age / 0.9
    layer = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    cx, cy = WIDTH / 2, HEIGHT * 0.40 + 250
    for index in range(18):
        angle = (index / 18) * math.tau
        reach = (70 + (index % 5) * 34) * (0.4 + 1.6 * ease_out(t))
        x = cx + math.cos(angle) * reach
        y = cy + math.sin(angle) * reach
        size = max(1.5, 6 * (1 - t))
        draw.ellipse([x - size, y - size, x + size, y + size], fill=rgba(color, 1 - t))
    image.alpha_composite(layer)


def draw_frame(t: float, tier: dict, gem: str, odds: float, power: float, luck: float, depth: int) -> Image.Image:
    color = tuple(tier["color"])
    image = base_background(color).copy()

    climb = ease_out(max(0.0, (t - 0.15) / 1.25))
    revealed = t >= BURST_AT
    spin = 12 * t
    draw_rays(image, color, spin, 0.6 + 0.4 * climb)
    draw_beam(image, color, 1 - 0.3 * climb)

    # Scrim
    scrim = Image.new("RGBA", image.size, (0, 0, 0, 0))
    ImageDraw.Draw(scrim).rectangle([0, 0, WIDTH, HEIGHT], fill=rgba(INK, 0.16 + 0.26 * climb))
    image.alpha_composite(scrim)

    orb_scale = 1 + (0.03 * math.sin(t * 7) if not revealed else 0.0)
    draw_orb(image, color, orb_scale, "?" if not revealed else "◆", 1 - climb * 0.4)

    draw = ImageDraw.Draw(image)
    cx = WIDTH / 2
    kicker_y = HEIGHT * 0.40 - 210
    draw.text(
        (cx, kicker_y),
        "RARE VEIN SIGNAL",
        font=font(19),
        fill=rgba(color, min(1, t / 0.3)),
        anchor="mm",
    )
    phrases = tier["callouts"]
    callout = phrases[min(len(phrases) - 1, max(0, int(climb * 2)))]
    if revealed:
        callout = f"{tier['label']} GEM"
    draw.text(
        (cx, kicker_y + 30),
        callout,
        font=font(21),
        fill=rgba(color if revealed else MUTED, min(1, t / 0.35)),
        anchor="mm",
    )

    tier_size = int(66 + 12 * math.sin(min(1, t / BURST_AT) * math.pi))
    if revealed:
        tier_size = int(88 + 10 * math.exp(-(t - BURST_AT) * 10))
    draw.text(
        (cx, HEIGHT * 0.40 + 150),
        tier["label"],
        font=font(tier_size),
        fill=rgba(color if revealed else WHITE, min(1, t / 0.3)),
        stroke_width=5,
        stroke_fill=rgba(INK, 0.75),
        anchor="mm",
    )

    shown_odds = max(1.0, 1 + (odds - 1) * climb)
    draw.text(
        (cx, HEIGHT * 0.40 + 218),
        odds_text(shown_odds),
        font=font(32),
        fill=rgba(color, min(1, t / 0.3)),
        anchor="mm",
    )
    stats = f"POWER x{1 + (power - 1) * climb:.2f}   ·   LUCK x{1 + (luck - 1) * climb:.2f}   ·   DEPTH {int(depth * climb)}"
    draw.text(
        (cx, HEIGHT * 0.40 + 252),
        stats,
        font=font(17, bold=False),
        fill=rgba(MUTED, min(1, t / 0.35)),
        anchor="mm",
    )

    if revealed:
        draw.text(
            (cx, HEIGHT * 0.40 + 306),
            gem,
            font=font(46),
            fill=rgba(WHITE, 1),
            stroke_width=4,
            stroke_fill=rgba(INK, 0.8),
            anchor="mm",
        )
        badge_w, badge_h = 250, 40
        badge_y = HEIGHT * 0.40 + 348
        draw.rounded_rectangle(
            [cx - badge_w / 2, badge_y - badge_h / 2, cx + badge_w / 2, badge_y + badge_h / 2],
            radius=20,
            fill=rgba(color, 1),
        )
        draw.text(
            (cx, badge_y - 1),
            "LEGENDARY" if tier["id"] == "legendary" else str(tier["id"]).upper(),
            font=font(17),
            fill=rgba(INK, 1),
            anchor="mm",
        )
        draw_sparks(image, color, t - BURST_AT)
        draw = ImageDraw.Draw(image)

    if t >= CONTINUE_AT:
        pill_w, pill_h = 340, 70
        pill_y = HEIGHT * 0.40 + 424
        draw.rounded_rectangle(
            [cx - pill_w / 2, pill_y - pill_h / 2, cx + pill_w / 2, pill_y + pill_h / 2],
            radius=18,
            fill=rgba(INK, 0.85),
            outline=rgba(color, 0.9),
            width=3,
        )
        draw.text((cx, pill_y - 1), "CONTINUE", font=font(24), fill=rgba(WHITE, 1), anchor="mm")
        draw.text(
            (cx, pill_y + 66),
            "SPACE OR CLICK TO CONTINUE",
            font=font(15, bold=False),
            fill=rgba(MUTED, 0.9),
            anchor="mm",
        )

    return image.convert("RGB")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="projects/hidden-gems/captures/showcase")
    parser.add_argument("--tier", default="legendary")
    parser.add_argument("--gem", default="Halcyon")
    parser.add_argument("--power", type=float, default=2.4)
    parser.add_argument("--luck", type=float, default=1.5)
    parser.add_argument("--depth", type=int, default=236)
    args = parser.parse_args()

    palette = load_palette()
    tier = palette["tiers"][args.tier]
    # The dump already applies the server's one-step promotion at the preview luck, so
    # the drawing never invents a rate the game would not show.
    odds = float(tier.get("odds15", tier["odds"]))
    out = (ROOT / args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)

    beats = {
        "signal": 0.35,
        "climb": 0.95,
        "burst": BURST_AT + 0.18,
        "reveal": 2.35,
    }
    for name, when in beats.items():
        image = draw_frame(when, tier, args.gem, odds, args.power, args.luck, args.depth)
        image.save(out / f"reveal-{name}.jpg", quality=90)
    print(f"stills: {len(beats)} -> {out}")

    try:
        import av
    except ImportError:
        print("PyAV is missing; stills only", file=sys.stderr)
        return 0

    clip_path = out / "reveal-timeline.mp4"
    container = av.open(str(clip_path), mode="w")
    stream = container.add_stream("libx264", rate=FPS)
    stream.width = WIDTH
    stream.height = HEIGHT
    stream.pix_fmt = "yuv420p"
    frames = int(DURATION * FPS)
    for index in range(frames):
        t = index / FPS
        image = draw_frame(t, tier, args.gem, odds, args.power, args.luck, args.depth)
        frame = av.VideoFrame.from_image(image)
        for packet in stream.encode(frame):
            container.mux(packet)
    for packet in stream.encode():
        container.mux(packet)
    container.close()
    print(f"clip: {frames} frames -> {clip_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
