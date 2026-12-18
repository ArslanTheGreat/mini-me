"""World pass 9 round 5: HudClient read and compact must reject NaN and infinite values."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "HudClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "HudClient.luau"


class T(unittest.TestCase):
    def test_non_finite_values_never_reach_the_chip_text(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            read = s[s.index("local function read("):s.index("local function compact(")]
            self.assertIn('if type(number) == "number" and number == number and number ~= math.huge and number ~= -math.huge then', read, str(p))
            self.assertLess(read.index("number == number"), read.index("return number"), str(p))
            compact = s[s.index("local function compact("):s.index("local function refresh()")]
            self.assertIn('if type(n) ~= "number" or n ~= n or n == math.huge or n == -math.huge then n = 0 end', compact, str(p))
            self.assertLess(compact.index("n ~= n"), compact.index("while n>=H.Radix"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
