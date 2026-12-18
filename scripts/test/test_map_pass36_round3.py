"""Map audit pass 36 round 3: RouteScan.part rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RouteScan.luau"
M = ROOT / "projects/hidden-gems/Server/RouteScan.luau"


class MapPass36Round3(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('local function part(')
            block = s[a:s.index('local FILL_SHARE_LIMIT', a) + len('local FILL_SHARE_LIMIT')]
            guard = 'if type(x) ~= "number" or type(y) ~= "number" or type(z) ~= "number"\n\t\tor x ~= x or y ~= y or z ~= z\n\t\tor math.abs(x) == math.huge or math.abs(y) == math.huge or math.abs(z) == math.huge then\n\t\treturn nil\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local p = Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
