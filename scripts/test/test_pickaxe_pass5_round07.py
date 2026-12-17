"""Pass 5 round 7: MineLife.playerHit refuses a dead player."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round07Test(unittest.TestCase):
    def test_player_hit_refuses_dead_player(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function MineLife.playerHit(player: Player, model: Model, amount: number?)"):code.index("function MineLife.report()")]
        self.assertIn("local ch = player and player.Character", fn)
        self.assertIn('local hum = ch and ch:FindFirstChildOfClass("Humanoid")', fn)
        self.assertIn('return false, "dead player"', fn)
        self.assertLess(fn.index('return false, "dead player"'), fn.index("for i, c in ipairs(alive) do"))


if __name__ == "__main__":
    unittest.main()
