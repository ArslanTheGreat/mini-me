"""Pass 39 round 7: PhysicalMining.pickaxeInHand refuses a non-Instance character.

New in pass 39: pass 38 guarded MineLife.pickaxeInHand character; the PhysicalMining copy still walked char:GetChildren unguarded.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        rest = code[code.index("local function pickaxeInHand(player: Player): Tool?"):]
        fn = rest[:rest.find("\nlocal function ", 10)]
        read = "local char = player.Character"
        guard = 'if char and typeof(char) ~= "Instance" then'
        reset = "char = nil"
        use = "if not char then"
        for line in (read, guard, reset, use):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(use))


if __name__ == "__main__":
    unittest.main()
