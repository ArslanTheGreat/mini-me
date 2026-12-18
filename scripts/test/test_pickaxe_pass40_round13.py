"""Pass 40 round 13: PickaxeSwing.r6JointOf refuses a non-Instance character.

New in pass 40: pass 26 round 6 guarded PickaxeSwing.playR6's character; r6JointOf still called GetDescendants on a non-Instance character.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round13Test(unittest.TestCase):
    def test_round_13_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function r6JointOf(character, name: string)'):code.index('local function toolOf(character)')]
        self.assertIn('if typeof(character) ~= "Instance" then', fn)
        self.assertIn('return nil', fn)
        self.assertIn('ipairs(character:GetDescendants())', fn)
        self.assertLess(fn.index('if typeof(character) ~= "Instance" then'), fn.index('return nil'))
        self.assertLess(fn.index('return nil'), fn.index('ipairs(character:GetDescendants())'))


if __name__ == "__main__":
    unittest.main()
