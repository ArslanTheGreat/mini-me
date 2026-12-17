"""Pass 11 round 9: MineLifeClient.pickTier rejects a NaN or infinite saved pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round09Test(unittest.TestCase):
    def test_pick_tier_fallback_for_bad_saved_pick(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function pickTier(): number"):code.index("local function swingArm(onImpact)")]
        self.assertIn('local p = player:GetAttribute("BETA_Pick")', fn)
        self.assertIn("if type(p) ~= \"number\" then", fn)
        self.assertIn("if not (p >= 1) or p == math.huge then", fn)
        self.assertLess(fn.index("if type(p) ~= \"number\" then"), fn.index("if not (p >= 1) or p == math.huge then"))
        self.assertLess(fn.index("if not (p >= 1) or p == math.huge then"), fn.index("return math.clamp(math.floor(p), 1, PickaxeTiers.MAX_TIER)"))


if __name__ == "__main__":
    unittest.main()
