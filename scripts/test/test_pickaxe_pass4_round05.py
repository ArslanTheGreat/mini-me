"""Pass 4 round 5: MineLife swingGap reads the equipped pickaxe Tier before BETA_Pick."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round05Test(unittest.TestCase):
    def test_swing_gap_reads_equipped_tier(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        gap = code[code.index("local function swingGap(player: Player): number"):code.index("local swingWired = nil")]
        self.assertIn("local pick = nil", gap)
        self.assertIn('local key = child:GetAttribute("Tier")', gap)
        self.assertIn("PickaxeLadder.byKey(key)", gap)
        self.assertIn('local rawPick = player:GetAttribute("BETA_Pick")', gap)
        self.assertIn('pick = tonumber(rawPick) or 1', gap)
        self.assertIn("local pickIndex = math.clamp(math.floor(pick), 1, #gaps)", gap)
        self.assertLess(gap.index('local key = child:GetAttribute("Tier")'), gap.index("local pickIndex"))


if __name__ == "__main__":
    unittest.main()
