"""World pass 18 round 13: FloorPatch.hasGround rejects non-finite coordinates."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/FloorPatch.luau'
M = ROOT / 'projects/hidden-gems/Server/FloorPatch.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function hasGround(at: Vector3, reach: number, ignore): boolean"):s.index("local function patch(")]
            self.assertIn('if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then', body, str(p))
            self.assertIn('return false', body, str(p))
            self.assertLess(body.index('at.X ~= at.X'), body.index("workspace:Raycast"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
