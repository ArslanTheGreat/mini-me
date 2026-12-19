"""Pass 40 round 12: PickaxeSwing.handOf refuses a non-Instance character.

New in pass 40: pass 40 round 11 guarded PickaxeSwing.toolOf's character; handOf still called FindFirstChild on a non-Instance character.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function handOf(character)'):code.index('local function r6JointOf(character, name: string)')]
        self.assertIn('if typeof(character) ~= "Instance" then', fn)
        self.assertIn('return nil', fn)
        self.assertIn('character:FindFirstChild("Right Arm")', fn)
        self.assertLess(fn.index('if typeof(character) ~= "Instance" then'), fn.index('return nil'))
        self.assertLess(fn.index('return nil'), fn.index('character:FindFirstChild("Right Arm")'))


if __name__ == "__main__":
    unittest.main()
