"""Pass 2 round 12: PhysicalMining reads the equipped pickaxe Tier before BETA_Pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PM = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass2Round12Test(unittest.TestCase):
    def test_tool_tier_uses_equipped_tool_attribute(self) -> None:
        code = strip_comments(PM.read_text(encoding="utf-8"))
        tool = code[code.index("local function toolOf(player: Player)"):code.index("local function sound(")]
        self.assertIn("local tool = pickaxeInHand(player)", tool)
        self.assertIn("local key = tool:GetAttribute(\"Tier\")", tool)
        self.assertIn("L.byKey(key)", tool)
        self.assertIn("local pick = nil", tool)
        self.assertIn("pick = player:GetAttribute(\"BETA_Pick\")", tool)
        self.assertIn("local tierPick = math.max(1, math.floor(pick))", code)
        self.assertNotIn("local tierPick = tonumber(player:GetAttribute(\"BETA_Pick\")) or 1", code)


if __name__ == "__main__":
    unittest.main()
