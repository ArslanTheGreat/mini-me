"""World pass 1 round 9: RusticLook/WorldPaint pale palette and lantern/brazier lights are muted."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"
LOOK = BETA / "RusticLook.luau"
PAINT = BETA / "WorldPaint.luau"
MAP_SERVER = ROOT / "projects" / "hidden-gems" / "Server"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def luma(rgb: tuple[int, int, int]) -> float:
    r, g, b = rgb
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0


def palette(path: Path) -> dict[str, tuple[int, int, int]]:
    src = read(path)
    block = re.search(r"local P = \{(.*?)\n\}", src, re.S).group(1)
    found = {}
    for name, r, g, b in re.findall(r"(\w+) = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", block):
        found[name] = (int(r), int(g), int(b))
    return found


class RusticLookPaletteTest(unittest.TestCase):
    def test_shared_palette_is_toned_and_identical(self) -> None:
        look, paint = palette(LOOK), palette(PAINT)
        for name in ("plaster", "flame", "glass"):
            self.assertIn(name, look)
            self.assertEqual(look[name], paint.get(name), f"{name} differs between look and paint")
            self.assertLessEqual(luma(look[name]), 0.73, f"{name} {look[name]} is too bright")

    def test_lanterns_braziers_and_air_are_muted(self) -> None:
        src = read(LOOK)
        self.assertNotIn("Color3.fromRGB(255, 168, 84)", src)
        self.assertRegex(src, r'Lantern pane[^\n]*(?:M\.Glass|Enum\.Material\.Glass)')
        self.assertRegex(src, r'Hanging lantern[^\n]*(?:M\.Glass|Enum\.Material\.Glass)')
        big = re.search(r"light\.Brightness = big and ([0-9.]+) or ([0-9.]+)", src)
        self.assertIsNotNone(big)
        self.assertLessEqual(max(float(v) for v in big.groups()), 1.35)
        for value in re.findall(r"light\.Brightness = ([0-9.]+)", src):
            self.assertLessEqual(float(value), 1.35)
        for value in re.findall(r"flicker\([^,\n]+,\s*light,\s*([0-9.]+)", src):
            self.assertLessEqual(float(value), 1.35)
        air = src[src.index("Look.AIR = {"):src.index("function Look.LocalAtmosphere")]
        colour = re.search(r"colour = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", air)
        self.assertIsNotNone(colour)
        self.assertLessEqual(luma(tuple(int(v) for v in colour.groups())), 0.70)

    def test_map_copies_match(self) -> None:
        self.assertEqual(read(LOOK), read(MAP_SERVER / "RusticLook.luau"))
        self.assertEqual(read(PAINT), read(MAP_SERVER / "WorldPaint.luau"))


if __name__ == "__main__":
    unittest.main()
