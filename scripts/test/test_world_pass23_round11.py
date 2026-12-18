"""World pass 23 round 11: RusticLook.deck guards cf, size and parent before size + Vector3.new."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticLook.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticLook.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index("local function deck(cf, size, parent)")
            body = s[a:s.index("local function stair(fromCf", a)]
            self.assertIn('if typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(parent) ~= "Instance" then', body, str(p))
            self.assertIn("cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z", body, str(p))
            self.assertIn("math.abs(size.Z) == math.huge then", body, str(p))
            self.assertLess(body.index('if typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(parent) ~= "Instance" then'), body.index("local ok = freeAt(cf, size + Vector3.new(2, 2, 2), 1)"), str(p))
            self.assertLess(body.index("math.abs(size.Z) == math.huge then"), body.index("local ok = freeAt(cf, size + Vector3.new(2, 2, 2), 1)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
