"""World pass 22 round 11: Clutter.lookoutSeat rejects a non-finite CFrame."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/Clutter.luau'
M = ROOT / 'projects/hidden-gems/Server/Clutter.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function lookoutSeat(cf, s)"):s.index("local function carvedSign(")]
            self.assertIn('if typeof(cf) ~= "CFrame" then', body, str(p))
            self.assertIn("local px, py, pz = cf.X, cf.Y, cf.Z", body, str(p))
            self.assertIn("math.abs(pz) == math.huge then", body, str(p))
            self.assertLess(body.index("math.abs(pz) == math.huge"), body.index("math.abs(pz) == math.huge") + 1, str(p))
            # the finite guard must come after the type guard and before the first part helper
            g = body.index("local px, py, pz = cf.X, cf.Y, cf.Z")
            self.assertGreater(g, body.index('if typeof(cf) ~= "CFrame" then'), str(p))
            first = min(x for x in (body.find("bx(", g), body.find("cyl(", g), body.find("LocalLight(", g)) if x != -1)
            self.assertLess(body.index("math.abs(pz) == math.huge then"), first, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
