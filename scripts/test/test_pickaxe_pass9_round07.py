"""Pass 9 round 7: PickaxeSwing.fireImpact reports contact time, not a late lag frame time."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round07Test(unittest.TestCase):
    def test_impact_time_clamped_under_lag(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function fireImpact(character, state)"):code.index("function PickaxeSwing.release(character)")]
        self.assertIn("local contactAt = state.contactTime or PickaxeClip.CONTACT_TIME", fn)
        self.assertIn("local impactAt = math.min(state.elapsed, contactAt)", fn)
        self.assertIn("state.firedAt = impactAt", fn)
        self.assertIn('character:SetAttribute("HG_ImpactAt", impactAt)', fn)
        self.assertNotIn('character:SetAttribute("HG_ImpactAt", state.elapsed)', fn)
        self.assertLess(fn.index("local impactAt = math.min(state.elapsed, contactAt)"), fn.index("state.firedAt = impactAt"))


if __name__ == "__main__":
    unittest.main()
