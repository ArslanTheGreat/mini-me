"""World pass 13 round 4: FindGround.start skips a find plinth with a non-finite position.

Fresh fault: Ground.start built a step, two lips and a ground probe from plinth.Position without
checking it was finite, so a malformed plinth produced NaN parts and a NaN ground read.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindGround.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FindGround.luau"


class T(unittest.TestCase):
    def test_plinth_position_is_finite_before_parts(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("for i, plinth in ipairs(plinths) do"):s.index("-- measure: is there ground")]
            guard = "if not (finiteNumber(p.X) and finiteNumber(p.Y) and finiteNumber(p.Z)) then"
            self.assertIn(guard + "\n\t\t\tcontinue\n\t\tend", block, str(p))
            self.assertLess(block.index("local p = plinth.Position"), block.index(guard), str(p))
            self.assertLess(block.index(guard), block.index('local step = Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
