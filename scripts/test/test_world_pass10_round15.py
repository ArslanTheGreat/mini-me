"""World pass 10 round 15: Landing classify, damage and flash reject non-finite speed and health.

Fresh fault: classify or damage with an infinite speed read as a heavy landing and dealt capped
damage, and a NaN health pair reached math.clamp in flash; non-number values errored math.abs.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Landing.luau"
M = ROOT / "projects" / "hidden-gems" / "Shared" / "Landing.luau"


class T(unittest.TestCase):
    def test_public_rules_reject_non_finite_values(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local function finite(value)", s, str(p))
            helper = s[s.index("local function finite(value)"):s.index("function Landing.classify")]
            self.assertIn('return type(value) == "number" and value == value and math.abs(value) ~= math.huge', helper, str(p))
            c = s[s.index("function Landing.classify("):s.index("function Landing.effect(")]
            self.assertIn('if not finite(speedDown) then\n\t\treturn "none"\n\tend', c, str(p))
            self.assertNotIn("math.abs(speedDown or 0)", c, str(p))
            d = s[s.index("function Landing.damage("):s.index("function Landing.flash(")]
            self.assertIn("if not finite(speedDown) then\n\t\treturn 0\n\tend", d, str(p))
            self.assertNotIn("math.abs(speedDown or 0)", d, str(p))
            f = s[s.index("function Landing.flash("):s.index("function Landing.heightFor(")]
            self.assertIn("if not finite(before) or not finite(after) then\n\t\treturn nil\n\tend", f, str(p))
            self.assertNotIn("(before or 0) - (after or 0)", f, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
