"""Pass 26 round 7: PickaxeSwing.release ignores a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.release(character)"):code.index("function PickaxeSwing.attach")]
        for line in ['if typeof(character) ~= "Instance" then', 'return true']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(character) ~= "Instance" then')
        self.assertLess(guard, fn.index('local state = character and active[character]'))
        block = fn[guard:fn.index('local state = character and active[character]')]
        self.assertIn('return true', block)


if __name__ == "__main__":
    unittest.main()
