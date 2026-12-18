"""World pass 15 round 18: GearPanel.screenWidth guards camera.ViewportSize type.

Fresh fault: screenWidth indexed camera.ViewportSize.X with no Vector2 check, so a camera object with a missing or malformed ViewportSize errored panel layout at load."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/GearPanel.luau'
M = ROOT / 'projects/hidden-gems/Client/GearPanel.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function screenWidth(): number'):s.index('local function panelWidth(): number')]
            self.assertIn('local viewport = camera.ViewportSize', block, str(p))
            self.assertIn('if typeof(viewport) ~= "Vector2" then\n\t\treturn 320\n\tend', block, str(p))
            self.assertIn('return finiteNumber(camera and camera.ViewportSize.X or 320, 320)', block, str(p))
            self.assertLess(block.index('typeof(viewport) ~= "Vector2"'), block.index('return finiteNumber(camera and camera.ViewportSize.X or 320, 320)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
