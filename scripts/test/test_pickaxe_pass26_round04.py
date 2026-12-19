"""Pass 26 round 4: Pickaxe.grip refuses a non-Instance tool or character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round04Test(unittest.TestCase):
    def test_round_04_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.grip(tool, character)"):code.index("function Pickaxe.ungrip(tool, character)")]
        for line in ['if typeof(tool) ~= "Instance" or typeof(character) ~= "Instance" then', 'return nil']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(tool) ~= "Instance" or typeof(character) ~= "Instance" then')
        self.assertLess(guard, fn.index('if tool.Parent ~= character then'))
        block = fn[guard:fn.index('if tool.Parent ~= character then')]
        self.assertIn('return nil', block)


if __name__ == "__main__":
    unittest.main()
