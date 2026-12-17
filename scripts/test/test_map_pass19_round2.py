"""Pass 19 round 2: GemkinPanel binds only the load-time camera, so a replaced camera never refits."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GemkinPanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GemkinPanel.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_camera_follow_is_bound(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function bindCamera()", source)
            self.assertIn('workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)', source)
            self.assertIn("bindCamera()", source)
            block = source[source.index("local function bindCamera()"):source.index('print("[Gemkin] button ready')]
            self.assertIn('camera:GetPropertyChangedSignal("ViewportSize")', block)
            self.assertIn("placeButton()", block)
            self.assertIn("fitPanel()", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
