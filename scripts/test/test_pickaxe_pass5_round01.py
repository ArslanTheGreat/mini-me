"""Pass 5 round 1: ToolOwn.equip refuses a dead Humanoid."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round01Test(unittest.TestCase):
    def test_equip_refuses_dead_humanoid(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolOwn.luau").read_text(encoding="utf-8"))
        equip = code[code.index("function ToolOwn.equip(player, id): string"):code.index("local started = false")]
        self.assertIn('if type(humanoid.Health) == "number" and humanoid.Health <= 0 then', equip)
        self.assertIn('return "dead humanoid"', equip)
        self.assertLess(equip.index('return "dead humanoid"'), equip.index("local tool = findOne(player, id)"))


if __name__ == "__main__":
    unittest.main()
