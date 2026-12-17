"""Pass 4 round 1: PhysicalMining.strike refuses a dead Humanoid before cooldown or effects."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round01Test(unittest.TestCase):
    def test_strike_refuses_dead_humanoid(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        strike = code[code.index("function PhysicalMining.strike"):code.index("local tier = seam:GetAttribute")]
        self.assertIn("local body = player.Character", strike)
        self.assertIn('local bodyHum = body and body:FindFirstChildOfClass("Humanoid")', strike)
        self.assertIn('if bodyHum and type(bodyHum.Health) == "number" and bodyHum.Health <= 0 then', strike)
        self.assertIn('return refuse(player, "a dead hand cannot cut a seam")', strike)
        self.assertLess(strike.index("if not hasPickaxe then"), strike.index("local body = player.Character"))
        self.assertLess(strike.index("local body = player.Character"), strike.index("local tool, pick = toolOf(player)"))


if __name__ == "__main__":
    unittest.main()
