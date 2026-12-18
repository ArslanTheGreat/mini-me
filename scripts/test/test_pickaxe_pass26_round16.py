"""Pass 26 round 16: MineLife.playerHit refuses a non-Instance player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function MineLife.playerHit(player: Player, model: Model, amount: number?)"):code.index("function MineLife.report")]
        for line in ['if typeof(player) ~= "Instance" then', 'return false, "no player"']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(player) ~= "Instance" then')
        self.assertLess(guard, fn.index('local ch = player and player.Character'))
        block = fn[guard:fn.index('local ch = player and player.Character')]
        self.assertIn('return false, "no player"', block)


if __name__ == "__main__":
    unittest.main()
