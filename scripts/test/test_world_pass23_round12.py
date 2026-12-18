"""World pass 23 round 12: RusticLook.stair rejects a non-finite CFrame."""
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
            a = s.index("local function stair(fromCf, steps, rise, run, parent)")
            body = s[a:s.index("local function ropeBridge(cf, length, parent)", a)]
            self.assertIn("fromCf.X ~= fromCf.X or fromCf.Y ~= fromCf.Y or fromCf.Z ~= fromCf.Z", body, str(p))
            self.assertIn("math.abs(fromCf.Z) == math.huge then", body, str(p))
            self.assertLess(body.index("math.abs(fromCf.Z) == math.huge then"), body.index("local made = 0"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
