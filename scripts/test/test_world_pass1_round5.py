"""World pass 1 round 5: RushHud.clampedWidth must reject a non-finite viewport width."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "RushHud.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "RushHud.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class RushHudFiniteWidthTest(unittest.TestCase):
    def test_clamped_width_uses_finite_screen(self) -> None:
        src = read(BETA)
        self.assertIn("local function finiteNumber(value, fallback)", src)
        start = src.index("local function clampedWidth(")
        end = src.index("local function corner(", start)
        block = src[start:end]
        self.assertIn("finiteNumber(camera and camera.ViewportSize.X, 320)", block)
        self.assertNotIn("local screen = camera and camera.ViewportSize.X or 320", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
