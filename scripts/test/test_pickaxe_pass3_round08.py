"""Pass 3 round 8: juice profile uses the equipped pickaxe Tier before BETA_Pick."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round08Test(unittest.TestCase):
    def test_juice_profile_reads_equipped_tier(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        pick = code[code.index("local function pickNow()"):code.index("local function profileNow()")]
        self.assertIn("local character = player.Character", pick)
        self.assertIn('child:GetAttribute("ToolId") == "pickaxe"', pick)
        self.assertIn('local key = child:GetAttribute("Tier")', pick)
        self.assertIn("for index, rowKey in ipairs(Juice.ORDER) do", pick)
        self.assertIn("return index", pick)
        self.assertIn('local rawPick = player:GetAttribute("BETA_Pick")', pick)
        self.assertIn('return rawPick', pick)
        profile = code[code.index("local function profileNow()"):code.index("local function shake(heavy: boolean)")]
        self.assertIn("return Juice.profile(pickNow())", profile)
        self.assertNotIn('player:GetAttribute("BETA_Pick")', profile)


if __name__ == "__main__":
    unittest.main()
