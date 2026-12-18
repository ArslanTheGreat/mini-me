"""World pass 15 round 19: GuidePanel.fit guards camera.ViewportSize type.

Fresh fault: fit read viewport.X and viewport.Y with no Vector2 check, so a camera object with a missing or malformed ViewportSize errored the panel fit."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/GuidePanel.luau'
M = ROOT / 'projects/hidden-gems/Client/GuidePanel.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function fit()'):s.index('local function ask(')]
            self.assertIn('if typeof(viewport) ~= "Vector2" then\n\t\tviewport = Vector2.new(360, 640)\n\tend', block, str(p))
            self.assertLess(block.index('typeof(viewport) ~= "Vector2"'), block.index('finiteNumber(viewport.X, 360)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
