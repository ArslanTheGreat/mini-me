"""Pass 3 round 2: the second Impact event on a break hit cannot double the hit juice."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round02Test(unittest.TestCase):
    def test_break_event_dedupes_hit_feedback(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        impact = code[code.index("local function onImpact"):code.index("local function bindTool")]
        self.assertIn("local lastImpactAt, lastImpactTier, lastImpactColour, lastImpactClock", code)
        self.assertIn("local now = os.clock()", impact)
        self.assertIn("local duplicate = lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour", impact)
        self.assertIn("lastImpactClock ~= nil and (now - lastImpactClock) < 0.05", impact)
        self.assertIn("if duplicate then", impact)
        self.assertIn("if breaking == true then\n\t\t\tshake(true)", impact)
        self.assertLess(impact.index("if duplicate then"), impact.index("flash(at, colour)"))
        self.assertIn("local dealt = seam and seam:GetAttribute(\"LastHitPoints\")", impact)


if __name__ == "__main__":
    unittest.main()
