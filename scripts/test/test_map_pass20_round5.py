"""Pass 20 round 5: TravelDoorsClient.screenWidth passes a NaN or infinite viewport width into panelWidth."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TravelDoorsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "TravelDoorsClient.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_screen_width_is_finite(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local function screenWidth(): number"):source.index("local function panelWidth(): number")]
            self.assertIn('if not camera then', block)
            self.assertIn("return camera and camera.ViewportSize.X or 320", block)
            self.assertIn("local screen = camera.ViewportSize.X", block)
            self.assertIn('if type(screen) ~= "number" or screen ~= screen or screen == math.huge or screen == -math.huge then', block)
            self.assertIn("return 320", block)
            self.assertIn("return screen", block)
            self.assertLess(block.index("local screen = camera.ViewportSize.X"), block.index("return screen"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
