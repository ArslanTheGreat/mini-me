"""Pass 26 round 8: PickaxeSwing.faceAim refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round08Test(unittest.TestCase):
    def test_round_08_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.faceAim(character, aim): boolean"):code.index("PickaxeSwing.Players = Players")]
        for line in ['if typeof(character) ~= "Instance" then', 'return false']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(character) ~= "Instance" then')
        self.assertLess(guard, fn.index('if not character or not character.Parent or not aim then'))
        block = fn[guard:fn.index('if not character or not character.Parent or not aim then')]
        self.assertIn('return false', block)


if __name__ == "__main__":
    unittest.main()
