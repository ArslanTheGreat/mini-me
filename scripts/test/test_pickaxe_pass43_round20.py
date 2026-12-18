"""Pass 43 round 20: MineLife.playerHit refuses a non-Instance player.Character.

New in pass 43: a fresh guard in the pickaxe, mining or tool lane.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function MineLife.playerHit(player: Player, model: Model, amount: number?)'):code.index('function MineLife.report()')]
        lines = [
        'local ch = player and player.Character',
        'if ch ~= nil and typeof(ch) ~= "Instance" then',
        'ch = nil',
        'local hum = ch and ch:FindFirstChildOfClass("Humanoid")',
        ]
        for line in lines:
            self.assertIn(line, fn)
        for earlier, later in zip(lines, lines[1:]):
            self.assertLess(fn.index(earlier), fn.index(later), earlier)


if __name__ == "__main__":
    unittest.main()
