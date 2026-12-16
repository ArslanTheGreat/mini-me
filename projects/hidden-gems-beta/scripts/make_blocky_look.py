#!/usr/bin/env python3
"""Draw the blocky kid reference textures (Shirt and Pants).

The blocky kid look is a stock R6 body dressed with two public Roblox catalog classic clothing
assets. These drawn sheets are reference art only; nothing here is uploaded. They show the look
we matched in the catalog:

* shirt (torso and both arms): near-black jacket, teal shirt at the chest, white cuffs at the hand ends
* pants (torso and both legs): dark denim trousers, light shoes at the foot ends

Both sheets use the official Roblox classic clothing template layout (the 585x559 unfolded
torso and limb panels). The 1024x512 masters place every panel at the same proportional
position as the official template, so the engine UVs land on the same faces.

Run (stdlib only, no Pillow needed):

    python3 projects/hidden-gems-beta/scripts/make_blocky_look.py
    python3 projects/hidden-gems-beta/scripts/make_blocky_look.py --out /tmp/look
"""

from __future__ import annotations

import argparse
import struct
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_OUT = HERE.parent / "assets" / "look"

TEMPLATE_W, TEMPLATE_H = 585, 559  # official Roblox classic shirt/pants template canvas
MASTER_W, MASTER_H = 1024, 512  # requested master layout canvas

# Official classic clothing template rectangles (x, y, w, h) in the 585x559 canvas.
# Torso: front and back are 128x128, sides 64x128, up and down 128x64.
TORSO_UP = (231, 8, 128, 64)
TORSO_FRONT = (231, 74, 128, 128)
TORSO_RIGHT = (165, 74, 64, 128)
TORSO_LEFT = (361, 74, 64, 128)
TORSO_BACK = (427, 74, 128, 128)
TORSO_DOWN = (231, 204, 128, 64)
# Right limb (viewer left): left, back, right, front strips at x 19, 85, 151, 217; caps above/below front.
RIGHT_LIMB = ((19, 355, 64, 128), (85, 355, 64, 128), (151, 355, 64, 128), (217, 355, 64, 128))
RIGHT_CAP_UP = (217, 289, 64, 64)
RIGHT_CAP_DOWN = (217, 485, 64, 64)
# Left limb (viewer right): front, left, back, right strips at x 308, 374, 440, 506; caps above/below front.
LEFT_LIMB = ((308, 355, 64, 128), (374, 355, 64, 128), (440, 355, 64, 128), (506, 355, 64, 128))
LEFT_CAP_UP = (308, 289, 64, 64)
LEFT_CAP_DOWN = (308, 485, 64, 64)

# Shirt palette.
JACKET = (21, 22, 27, 255)
JACKET_LIGHT = (35, 37, 46, 255)
JACKET_DARK = (12, 13, 17, 255)
JACKET_SEAM = (50, 53, 63, 255)
TEAL = (24, 132, 128, 255)
TEAL_LIGHT = (39, 158, 150, 255)
TEAL_DARK = (16, 100, 98, 255)
CUFF = (240, 240, 234, 255)
CUFF_SHADE = (208, 210, 204, 255)

# Pants palette.
DENIM = (32, 45, 68, 255)
DENIM_LIGHT = (48, 66, 96, 255)
DENIM_DARK = (20, 29, 46, 255)
DENIM_SEAM = (96, 118, 148, 255)
BELT = (18, 19, 23, 255)
BUCKLE = (176, 180, 186, 255)
SHOE = (232, 230, 220, 255)
SHOE_SHADE = (198, 198, 190, 255)
SOLE = (176, 178, 172, 255)


class Canvas:
    """An RGBA pixel buffer with rectangle fills and a stdlib PNG writer."""

    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.pixels = bytearray(width * height * 4)  # unused template area stays transparent

    def fill(self, x0: int, y0: int, x1: int, y1: int, color: tuple[int, int, int, int]) -> None:
        x0 = max(0, min(self.width, x0))
        x1 = max(0, min(self.width, x1))
        y0 = max(0, min(self.height, y0))
        y1 = max(0, min(self.height, y1))
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(color) * (x1 - x0)
        for y in range(y0, y1):
            start = (y * self.width + x0) * 4
            self.pixels[start:start + len(row)] = row

    def pixel(self, x: int, y: int) -> tuple[int, int, int, int]:
        start = (y * self.width + x) * 4
        return tuple(self.pixels[start:start + 4])

    def png_bytes(self) -> bytes:
        raw = bytearray()
        stride = self.width * 4
        for y in range(self.height):
            raw.append(0)
            raw.extend(self.pixels[y * stride:(y + 1) * stride])

        def chunk(tag: bytes, data: bytes) -> bytes:
            body = tag + data
            return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

        header = struct.pack(">IIBBBBB", self.width, self.height, 8, 6, 0, 0, 0)
        return (
            b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b"")
        )


class Panel:
    """One template rectangle, drawn in that panel's own template pixel units."""

    def __init__(self, canvas: Canvas, rect: tuple[int, int, int, int], sx: float, sy: float) -> None:
        x, y, w, h = rect
        self.canvas = canvas
        self.lx, self.ly = x, y
        self.lw, self.lh = w, h
        self.x0 = round(x * sx)
        self.y0 = round(y * sy)
        self.x1 = round((x + w) * sx)
        self.y1 = round((y + h) * sy)

    def fill(self, lx: int, ly: int, lw: int, lh: int, color: tuple[int, int, int, int]) -> None:
        pw = self.x1 - self.x0
        ph = self.y1 - self.y0
        px0 = self.x0 + round(lx * pw / self.lw)
        px1 = self.x0 + round((lx + lw) * pw / self.lw)
        py0 = self.y0 + round(ly * ph / self.lh)
        py1 = self.y0 + round((ly + lh) * ph / self.lh)
        self.canvas.fill(px0, py0, px1, py1, color)


def torso_panels(canvas: Canvas, sx: float, sy: float) -> dict[str, Panel]:
    return {
        "up": Panel(canvas, TORSO_UP, sx, sy),
        "front": Panel(canvas, TORSO_FRONT, sx, sy),
        "right": Panel(canvas, TORSO_RIGHT, sx, sy),
        "left": Panel(canvas, TORSO_LEFT, sx, sy),
        "back": Panel(canvas, TORSO_BACK, sx, sy),
        "down": Panel(canvas, TORSO_DOWN, sx, sy),
    }


def limb_panels(canvas: Canvas, sx: float, sy: float, strips: tuple,
                up: tuple, down: tuple) -> tuple[list[Panel], Panel, Panel]:
    return [Panel(canvas, rect, sx, sy) for rect in strips], Panel(canvas, up, sx, sy), Panel(canvas, down, sx, sy)


def draw_shirt_torso_front(p: Panel) -> None:
    p.fill(0, 0, 128, 128, JACKET)
    p.fill(0, 0, 128, 6, JACKET_LIGHT)
    p.fill(0, 122, 128, 6, JACKET_DARK)
    p.fill(0, 0, 4, 128, JACKET_DARK)
    p.fill(124, 0, 4, 128, JACKET_DARK)
    # Teal shirt visible in the open jacket at the chest.
    p.fill(42, 0, 44, 74, TEAL)
    p.fill(42, 0, 44, 5, TEAL_DARK)
    p.fill(48, 10, 2, 52, TEAL_LIGHT)
    p.fill(63, 6, 2, 68, TEAL_DARK)
    # Jacket lapels framing the teal chest.
    p.fill(34, 0, 8, 74, JACKET_LIGHT)
    p.fill(86, 0, 8, 74, JACKET_LIGHT)
    p.fill(42, 0, 2, 74, JACKET_SEAM)
    p.fill(84, 0, 2, 74, JACKET_SEAM)
    # Closed jacket below the chest.
    p.fill(63, 74, 2, 48, JACKET_SEAM)
    p.fill(62, 78, 4, 9, JACKET_LIGHT)
    p.fill(16, 96, 28, 2, JACKET_SEAM)
    p.fill(84, 96, 28, 2, JACKET_SEAM)


def draw_shirt_torso_back(p: Panel) -> None:
    p.fill(0, 0, 128, 128, JACKET)
    p.fill(0, 0, 128, 6, JACKET_LIGHT)
    p.fill(0, 122, 128, 6, JACKET_DARK)
    p.fill(0, 0, 4, 128, JACKET_DARK)
    p.fill(124, 0, 4, 128, JACKET_DARK)
    p.fill(40, 0, 48, 7, JACKET_DARK)
    p.fill(63, 6, 2, 116, JACKET_DARK)
    p.fill(10, 34, 108, 2, JACKET_LIGHT)
    p.fill(16, 84, 96, 2, JACKET_SEAM)


def draw_shirt_torso_side(p: Panel) -> None:
    p.fill(0, 0, 64, 128, JACKET)
    p.fill(0, 0, 64, 14, JACKET_DARK)
    p.fill(0, 120, 64, 8, JACKET_DARK)
    p.fill(0, 40, 64, 2, JACKET_SEAM)
    p.fill(0, 0, 3, 128, JACKET_DARK)
    p.fill(61, 0, 3, 128, JACKET_DARK)


def draw_shirt_torso_up(p: Panel) -> None:
    p.fill(0, 0, 128, 64, JACKET)
    p.fill(0, 0, 128, 4, JACKET_DARK)
    p.fill(0, 60, 128, 4, JACKET_DARK)
    # Teal collar ring around the neck.
    p.fill(40, 10, 48, 44, TEAL)
    p.fill(48, 16, 32, 32, TEAL_DARK)
    p.fill(36, 10, 4, 44, JACKET_LIGHT)
    p.fill(88, 10, 4, 44, JACKET_LIGHT)


def draw_shirt_torso_down(p: Panel) -> None:
    p.fill(0, 0, 128, 64, JACKET)
    p.fill(44, 0, 40, 64, TEAL)
    p.fill(0, 0, 8, 64, JACKET_DARK)
    p.fill(120, 0, 8, 64, JACKET_DARK)


def draw_shirt_sleeve(p: Panel) -> None:
    p.fill(0, 0, 64, 128, JACKET)
    p.fill(0, 0, 64, 4, JACKET_DARK)
    p.fill(0, 0, 3, 128, JACKET_DARK)
    p.fill(61, 0, 3, 128, JACKET_DARK)
    p.fill(8, 44, 48, 2, JACKET_LIGHT)
    p.fill(8, 76, 48, 2, JACKET_SEAM)
    # White cuff at the hand end of the sleeve.
    p.fill(0, 106, 64, 2, JACKET_DARK)
    p.fill(0, 108, 64, 20, CUFF)
    p.fill(0, 108, 64, 2, CUFF_SHADE)
    p.fill(0, 124, 64, 4, CUFF_SHADE)


def draw_shirt_arm_up(p: Panel) -> None:
    p.fill(0, 0, 64, 64, JACKET)
    p.fill(0, 0, 64, 4, JACKET_DARK)
    p.fill(0, 60, 64, 4, JACKET_DARK)
    p.fill(0, 0, 4, 64, JACKET_DARK)
    p.fill(60, 0, 4, 64, JACKET_DARK)


def draw_shirt_arm_down(p: Panel) -> None:
    p.fill(0, 0, 64, 64, CUFF)
    p.fill(0, 0, 64, 4, CUFF_SHADE)
    p.fill(0, 60, 64, 4, CUFF_SHADE)
    p.fill(0, 0, 4, 64, CUFF_SHADE)
    p.fill(60, 0, 4, 64, CUFF_SHADE)


def draw_pants_torso_front(p: Panel) -> None:
    p.fill(0, 0, 128, 128, DENIM)
    p.fill(0, 0, 4, 128, DENIM_DARK)
    p.fill(124, 0, 4, 128, DENIM_DARK)
    p.fill(0, 124, 128, 4, DENIM_DARK)
    # Waistband with belt and buckle.
    p.fill(0, 0, 128, 14, BELT)
    p.fill(54, 1, 20, 12, BUCKLE)
    p.fill(60, 4, 8, 6, BELT)
    p.fill(24, 0, 4, 14, DENIM_LIGHT)
    p.fill(100, 0, 4, 14, DENIM_LIGHT)
    # Fly seam, stitches and pocket lines.
    p.fill(62, 14, 2, 46, DENIM_DARK)
    p.fill(65, 14, 1, 46, DENIM_SEAM)
    p.fill(12, 18, 28, 2, DENIM_SEAM)
    p.fill(88, 18, 28, 2, DENIM_SEAM)
    p.fill(12, 66, 20, 2, DENIM_LIGHT)
    p.fill(96, 84, 20, 2, DENIM_LIGHT)


def draw_pants_torso_back(p: Panel) -> None:
    p.fill(0, 0, 128, 128, DENIM)
    p.fill(0, 0, 4, 128, DENIM_DARK)
    p.fill(124, 0, 4, 128, DENIM_DARK)
    p.fill(0, 124, 128, 4, DENIM_DARK)
    p.fill(0, 0, 128, 14, BELT)
    p.fill(24, 0, 4, 14, DENIM_LIGHT)
    p.fill(60, 0, 4, 14, DENIM_LIGHT)
    p.fill(100, 0, 4, 14, DENIM_LIGHT)
    p.fill(63, 14, 2, 114, DENIM_DARK)
    # Back pockets.
    p.fill(18, 30, 28, 32, DENIM_LIGHT)
    p.fill(18, 30, 28, 2, DENIM_SEAM)
    p.fill(18, 60, 28, 2, DENIM_DARK)
    p.fill(18, 30, 2, 32, DENIM_DARK)
    p.fill(44, 30, 2, 32, DENIM_DARK)
    p.fill(82, 30, 28, 32, DENIM_LIGHT)
    p.fill(82, 30, 28, 2, DENIM_SEAM)
    p.fill(82, 60, 28, 2, DENIM_DARK)
    p.fill(82, 30, 2, 32, DENIM_DARK)
    p.fill(108, 30, 2, 32, DENIM_DARK)


def draw_pants_torso_side(p: Panel) -> None:
    p.fill(0, 0, 64, 128, DENIM)
    p.fill(0, 0, 64, 14, BELT)
    p.fill(0, 0, 3, 128, DENIM_DARK)
    p.fill(61, 0, 3, 128, DENIM_DARK)
    p.fill(31, 14, 2, 114, DENIM_SEAM)
    p.fill(0, 124, 64, 4, DENIM_DARK)


def draw_pants_torso_up(p: Panel) -> None:
    p.fill(0, 0, 128, 64, BELT)
    p.fill(0, 0, 128, 4, DENIM_DARK)
    p.fill(0, 60, 128, 4, DENIM_DARK)
    p.fill(0, 0, 6, 64, DENIM_DARK)
    p.fill(122, 0, 6, 64, DENIM_DARK)


def draw_pants_torso_down(p: Panel) -> None:
    p.fill(0, 0, 128, 64, DENIM)
    p.fill(0, 0, 128, 4, DENIM_DARK)
    p.fill(0, 0, 6, 64, DENIM_DARK)
    p.fill(122, 0, 6, 64, DENIM_DARK)
    p.fill(62, 0, 4, 64, DENIM_DARK)


def draw_pants_leg(p: Panel, front: bool) -> None:
    p.fill(0, 0, 64, 128, DENIM)
    p.fill(0, 0, 64, 4, DENIM_DARK)
    p.fill(0, 0, 4, 128, DENIM_DARK)
    p.fill(60, 0, 4, 128, DENIM_DARK)
    p.fill(16, 8, 32, 84, DENIM_LIGHT)
    p.fill(31, 4, 2, 92, DENIM_DARK)
    # Light shoe at the foot end of the leg.
    p.fill(0, 98, 64, 4, SHOE_SHADE)
    p.fill(0, 102, 64, 20, SHOE)
    p.fill(0, 122, 64, 6, SOLE)
    if front:
        p.fill(22, 106, 20, 2, SHOE_SHADE)
        p.fill(22, 112, 20, 2, SHOE_SHADE)


def draw_pants_leg_up(p: Panel) -> None:
    p.fill(0, 0, 64, 64, DENIM)
    p.fill(0, 0, 64, 4, DENIM_DARK)
    p.fill(0, 60, 64, 4, DENIM_DARK)
    p.fill(0, 0, 4, 64, DENIM_DARK)
    p.fill(60, 0, 4, 64, DENIM_DARK)


def draw_pants_leg_down(p: Panel) -> None:
    p.fill(0, 0, 64, 64, SOLE)
    p.fill(0, 0, 64, 3, SHOE_SHADE)
    p.fill(0, 61, 64, 3, SHOE_SHADE)


def render_shirt(width: int, height: int) -> Canvas:
    canvas = Canvas(width, height)
    sx, sy = width / TEMPLATE_W, height / TEMPLATE_H
    torso = torso_panels(canvas, sx, sy)
    draw_shirt_torso_front(torso["front"])
    draw_shirt_torso_back(torso["back"])
    draw_shirt_torso_side(torso["right"])
    draw_shirt_torso_side(torso["left"])
    draw_shirt_torso_up(torso["up"])
    draw_shirt_torso_down(torso["down"])
    for strips, up, down in (
        limb_panels(canvas, sx, sy, RIGHT_LIMB, RIGHT_CAP_UP, RIGHT_CAP_DOWN),
        limb_panels(canvas, sx, sy, LEFT_LIMB, LEFT_CAP_UP, LEFT_CAP_DOWN),
    ):
        for sleeve in strips:
            draw_shirt_sleeve(sleeve)
        draw_shirt_arm_up(up)
        draw_shirt_arm_down(down)
    return canvas


def render_pants(width: int, height: int) -> Canvas:
    canvas = Canvas(width, height)
    sx, sy = width / TEMPLATE_W, height / TEMPLATE_H
    torso = torso_panels(canvas, sx, sy)
    draw_pants_torso_front(torso["front"])
    draw_pants_torso_back(torso["back"])
    draw_pants_torso_side(torso["right"])
    draw_pants_torso_side(torso["left"])
    draw_pants_torso_up(torso["up"])
    draw_pants_torso_down(torso["down"])
    for strips, up, down in (
        limb_panels(canvas, sx, sy, RIGHT_LIMB, RIGHT_CAP_UP, RIGHT_CAP_DOWN),
        limb_panels(canvas, sx, sy, LEFT_LIMB, LEFT_CAP_UP, LEFT_CAP_DOWN),
    ):
        for index, leg in enumerate(strips):
            draw_pants_leg(leg, front=(index == 3))
        draw_pants_leg_up(up)
        draw_pants_leg_down(down)
    return canvas


def build(out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for kind, render in (("shirt", render_shirt), ("pants", render_pants)):
        master = render(MASTER_W, MASTER_H)
        path = out_dir / f"{kind}-blocky-kid.png"
        path.write_bytes(master.png_bytes())
        written.append(path)
    return written


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default=str(DEFAULT_OUT), help="output folder (default: assets/look)")
    args = parser.parse_args()
    out_dir = Path(args.out)
    for path in build(out_dir):
        data = path.read_bytes()
        width, height = struct.unpack(">II", data[16:24])
        try:
            shown = path.relative_to(HERE.parent)
        except ValueError:
            shown = path
        print(f"{shown}  {width}x{height}  {len(data)} bytes")


if __name__ == "__main__":
    main()
