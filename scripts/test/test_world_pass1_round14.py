"""World pass 1 round 14: WorldMotion waterfall whites are muted and no longer Neon."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "WorldMotion.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "WorldMotion.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def luma(rgb: tuple[int, int, int]) -> float:
    r, g, b = rgb
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0


class WorldMotionWaterWhitesTest(unittest.TestCase):
    def test_water_highlights_are_muted_and_glass(self) -> None:
        src = read(BETA)
        for name in ("Wash", "WashLine", "Streak", "FoamBand", "SplashRing"):
            m = re.search(rf'"{name}".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', src, re.S)
            self.assertIsNotNone(m, f"missing colour for {name}")
            rgb = tuple(int(v) for v in m.groups())
            self.assertLessEqual(luma(rgb), 0.74, f"{name} {rgb} is too bright")
        for name in ("WashLine", "FoamBand", "SplashRing"):
            line = next(line for line in src.splitlines() if f'"{name}"' in line)
            self.assertIn("Enum.Material.Glass", line, name)
            self.assertNotIn("Enum.Material.Neon", line, name)
        spray = re.search(r"emitter\.Color = ColorSequence\.new\(Color3\.fromRGB\((\d+), (\d+), (\d+)\)\)", src)
        self.assertIsNotNone(spray)
        self.assertLessEqual(luma(tuple(int(v) for v in spray.groups())), 0.74)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
