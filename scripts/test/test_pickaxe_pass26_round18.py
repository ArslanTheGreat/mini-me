"""Pass 26 round 18: PickaxeCarry.detach ignores a non-Instance character or tool."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.detach(tool, character)"):code.index("function PickaxeCarry.reset")]
        for line in ['if character ~= nil and typeof(character) ~= "Instance" then', 'character = nil']:
            self.assertIn(line, fn)
        guard = fn.index('if character ~= nil and typeof(character) ~= "Instance" then')
        self.assertLess(guard, fn.index('local st = state'))
        block = fn[guard:fn.index('local st = state')]
        self.assertIn('character = nil', block)


if __name__ == "__main__":
    unittest.main()
