"""World pass 23 round 9: RusticLook.ropeBridge rejects a non-finite CFrame."""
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
            a = s.index("local function ropeBridge(cf, length, parent)")
            body = s[a:s.index("function Look.heights()", a)]
            self.assertIn("cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z", body, str(p))
            self.assertIn("math.abs(cf.Z) == math.huge then", body, str(p))
            self.assertLess(body.index("math.abs(cf.Z) == math.huge then"), body.index('folder("Rope bridges", parent)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
