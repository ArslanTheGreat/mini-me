"""Pass 26 round 6: PickaxeSwing.playR6 refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round06Test(unittest.TestCase):
    def test_round_06_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(")]
        for line in ['if typeof(character) ~= "Instance" then', 'return 0']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(character) ~= "Instance" then')
        self.assertLess(guard, fn.index('local tool = toolOf(character)'))
        block = fn[guard:fn.index('local tool = toolOf(character)')]
        self.assertIn('return 0', block)


if __name__ == "__main__":
    unittest.main()
