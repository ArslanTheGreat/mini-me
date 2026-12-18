"""PhotoHelper.floorUnder sanitizes non-finite heights.

Fresh fault: floorUnder used raw fromY and fallbackY in the ray origin and the fallback return, so a NaN or infinite height produced a broken camera point.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/PhotoHelper.luau'
M = ROOT / 'projects/hidden-gems/Client/PhotoHelper.luau'


class T(unittest.TestCase):
    def test_floor_under_requires_finite_heights(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function floorUnder('):s.index('local function releaseCamera')]
            self.assertIn('\tif type(fromY) ~= "number" or fromY ~= fromY or math.abs(fromY) == math.huge then\n\t\tfromY = 0\n\tend\n\tif type(fallbackY) ~= "number" or fallbackY ~= fallbackY or math.abs(fallbackY) == math.huge then\n\t\tfallbackY = fromY\n\tend', block, str(p))
            self.assertIn('return hit and hit.Position.Y or (fallbackY or fromY)', block, str(p))
            self.assertLess(block.index('\tif type(fromY) ~= "number"'), block.index('workspace:Raycast(Vector3.new(x, fromY, z)'), str(p))
            self.assertLess(block.index('workspace:Raycast(Vector3.new(x, fromY, z)'), block.index('return hit and hit.Position.Y or (fallbackY or fromY)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
