"""World pass 8 round 1: UltimateBar must release the finished outcome back to the bar label."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateBar.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "UltimateBar.luau"


class T(unittest.TestCase):
    def test_outcome_has_a_finite_hold_and_draw_repaints(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            for phrase in (
                "local OUTCOME_HOLD = 3.0",
                "local outcomeText = nil",
                "local outcomeUntil = 0",
                "if outcomeText and now < outcomeUntil then",
                "outcomeText = nil",
                "outcomeUntil = os.clock() + OUTCOME_HOLD",
                "label.Text = text",
                "local lastShare = nil",
            ):
                self.assertIn(phrase, s, str(p))
            draw = s[s.index("local function draw()"):s.index("local function fire()")]
            self.assertIn("local now = os.clock()", draw, str(p))
            self.assertIn("if outcomeText and now < outcomeUntil then", draw, str(p))
            self.assertLess(draw.index("if outcomeText and now < outcomeUntil then"),
                            draw.index("if text ~= lastText then"), str(p))
            done = s[s.index("done = function()"):]
            done = done[:done.index("end,")]
            self.assertIn('outcomeText = tostring(payload.outcome or payload.name or "")', done, str(p))
            self.assertIn("outcomeUntil = os.clock() + OUTCOME_HOLD", done, str(p))
            self.assertIn("lastText = nil", done, str(p))
            self.assertIn("draw()", done, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
