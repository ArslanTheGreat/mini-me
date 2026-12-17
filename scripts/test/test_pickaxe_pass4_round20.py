"""Pass 4 round 20: MineLifeClient.pickTier reads the equipped pickaxe Tier before BETA_Pick."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round20Test(unittest.TestCase):
    def test_pick_tier_reads_equipped_tier(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        pick = code[code.index("local function pickTier(): number"):code.index("local function swingArm(onImpact)")]
        self.assertIn("local ch = player.Character", pick)
        self.assertIn('local key = child:GetAttribute("Tier")', pick)
        self.assertIn("PickaxeTiers.byKey(key)", pick)
        self.assertIn("local record = PickaxeTiers.byKey(key)", pick)
        self.assertIn("return math.clamp(math.floor(record.pick), 1, PickaxeTiers.MAX_TIER)", pick)
        self.assertIn('local p = player:GetAttribute("BETA_Pick")', pick)
        self.assertIn("return math.clamp(math.floor(p), 1, PickaxeTiers.MAX_TIER)", pick)
        self.assertLess(pick.index("PickaxeTiers.byKey(key)"), pick.index('local p = player:GetAttribute("BETA_Pick")'))


if __name__ == "__main__":
    unittest.main()
