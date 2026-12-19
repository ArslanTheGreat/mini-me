"""Pass 39 round 1: PickaxeCarry.reset refuses a non-Instance player character.

New in pass 39: Pass 38 guarded the carry config and other character walks; PickaxeCarry.reset still read player.Character and walked a non-Instance value.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.reset()"):code.index("player.CharacterRemoving:Connect")]
        guard = 'if current and typeof(current) ~= "Instance" then'
        reset = "current = nil"
        read = "local current = player.Character"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index("if current then"))


if __name__ == "__main__":
    unittest.main()
