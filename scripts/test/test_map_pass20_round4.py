"""Pass 20 round 4: RushHud reads a NaN or infinite camera ViewportSize into the line and carry widths."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "RushHud.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "RushHud.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_viewport_sides_are_finite(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function finiteNumber(value, fallback)", source)
            self.assertIn('if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then', source)
            self.assertIn("local screen = camera and camera.ViewportSize.X or 320", source)
            self.assertIn("screen = finiteNumber(screen, 320)", source)
            self.assertIn("local screenW = finiteNumber(camera and camera.ViewportSize.X or 320, 320)", source)
            self.assertIn("local screenH = finiteNumber(camera and camera.ViewportSize.Y or 600, 600)", source)
            self.assertNotIn("local screenW = camera and camera.ViewportSize.X or 320", source)
            self.assertNotIn("local screenH = camera and camera.ViewportSize.Y or 600", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
