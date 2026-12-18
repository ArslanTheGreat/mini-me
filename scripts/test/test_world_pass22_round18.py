"""World pass 22 round 18: FloorPatch.slab rejects a non-finite CFrame."""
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
            a = s.index("local function slab(")
            body = s[a:s.index("local function finiteCoordinate(", a)]
            self.assertIn('if typeof(cf) ~= "CFrame" or typeof(parent) ~= "Instance" then', body, str(p))
            self.assertIn("cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z", body, str(p))
            self.assertIn("math.abs(cf.Z) == math.huge then", body, str(p))
            self.assertLess(body.index("cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z"), body.index('Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
