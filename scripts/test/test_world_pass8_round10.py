"""World pass 8 round 10: SeamWalk must reject NaN and infinite inputs in clearance, next and pullOut."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamWalk.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamWalk.luau"


class T(unittest.TestCase):
    def test_non_finite_guards_in_three_functions(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            clear = s[s.index("function SeamWalk.clearance("):s.index("-- The next point")]
            self.assertIn("if x ~= x or z ~= z or x == math.huge or x == -math.huge or z == math.huge or z == -math.huge then", clear, str(p))
            self.assertIn("return 0", clear, str(p))
            self.assertLess(clear.index("if x ~= x or z ~= z"), clear.index("local best = math.huge"), str(p))
            nxt = s[s.index("function SeamWalk.next("):s.index("-- The nearest clear point")]
            self.assertIn("if length ~= length or length == math.huge then", nxt, str(p))
            self.assertIn('return px, pz, "hold", SeamWalk.clearance(px, pz, seams)', nxt, str(p))
            self.assertLess(nxt.index("if length ~= length or length == math.huge then"), nxt.index("local function try"), str(p))
            pull = s[s.index("function SeamWalk.pullOut("):]
            self.assertIn("if x ~= x or z ~= z or x == math.huge or x == -math.huge or z == math.huge or z == -math.huge then", pull, str(p))
            self.assertIn("return hx, hz, SeamWalk.clearance(hx, hz, seams)", pull, str(p))
            self.assertLess(pull.index("if x ~= x or z ~= z"), pull.index("for ring = 1, 12 do"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
