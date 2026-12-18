"""World pass 17 round 18: FloorPatch.slab guards its CFrame and parent."""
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
            body = s[s.index("local function slab(cf, parent)"):s.index("local function finiteCoordinate(value: any): boolean")]
            self.assertIn('if typeof(cf) ~= "CFrame" or typeof(parent) ~= "Instance" then', body, str(p))
            self.assertIn('return nil', body, str(p))
            self.assertLess(body.index('typeof(cf) ~= "CFrame"'), body.index('Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
