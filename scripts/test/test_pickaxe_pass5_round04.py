"""Pass 5 round 4: MineLife.hurt skips a dead player."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round04Test(unittest.TestCase):
    def test_hurt_skips_dead_player(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function hurt(player: Player, amount: number, from: Vector3)"):code.index("local function resetVitals(player: Player)")]
        self.assertIn('local hum = ch and ch:FindFirstChildOfClass("Humanoid")', fn)
        self.assertIn('if hum and type(hum.Health) == "number" and hum.Health <= 0 then return end', fn)
        self.assertLess(fn.index('if hum and type(hum.Health) == "number" and hum.Health <= 0 then return end'), fn.index("Mine_Health"))


if __name__ == "__main__":
    unittest.main()
