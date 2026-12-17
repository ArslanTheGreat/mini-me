"""Pass 5 round 17: PickaxeJuiceClient.onImpact reads the equipped pickaxe tier for hitPoints."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round17Test(unittest.TestCase):
    def test_juice_hitpoints_uses_equipped_tier(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onImpact(at, _tier, hitColour, breaking)"):code.index("local function bindTool(tool)")]
        self.assertIn("Juice.hitPoints(pickNow(), hits)", fn)
        self.assertNotIn('Juice.hitPoints(player:GetAttribute("BETA_Pick"), hits)', fn)


if __name__ == "__main__":
    unittest.main()
