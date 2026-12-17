"""World pass 1 round 10: VillageCavern post grade must stop blooming a white surface."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def luma(rgb: tuple[int, int, int]) -> float:
    r, g, b = rgb
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0


class VillageCavernPostGradeTest(unittest.TestCase):
    def test_post_grade_is_hazy_not_blown(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            block = src[src.index("local function applyPalette()"):src.index("local function part(")]
            def num(label: str) -> float:
                m = re.search(rf"{label} = (-?[0-9.]+)", block)
                self.assertIsNotNone(m, f"{path.name}: missing {label}")
                return float(m.group(1))
            self.assertLessEqual(num("Intensity"), 0.18, path)
            self.assertGreaterEqual(num("Threshold"), 1.6, path)
            self.assertGreaterEqual(num("Density"), 0.22, path)
            self.assertGreaterEqual(num("Haze"), 0.65, path)
            self.assertLessEqual(num("Glare"), 0.06, path)
            tint = re.search(r"TintColor = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", block)
            self.assertIsNotNone(tint)
            self.assertLessEqual(max(int(v) for v in tint.groups()), 240)
            atmo = re.search(r"atmo\.Color = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", block)
            self.assertIsNotNone(atmo)
            self.assertLessEqual(luma(tuple(int(v) for v in atmo.groups())), 0.68)

    def test_both_copies_are_treated(self) -> None:
        self.assertIn("Intensity = 0.16", read(BETA))
        self.assertIn("Intensity = 0.16", read(MAP))


if __name__ == "__main__":
    unittest.main()
