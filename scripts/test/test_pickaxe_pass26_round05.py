"""Pass 26 round 5: PickaxeSwing.attach refuses a non-Instance tool or character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round05Test(unittest.TestCase):
    def test_round_05_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.attach(tool, character)"):code.index("function PickaxeSwing.detach")]
        for line in ['if typeof(character) ~= "Instance" or typeof(tool) ~= "Instance" then', 'return nil']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(character) ~= "Instance" or typeof(tool) ~= "Instance" then')
        self.assertLess(guard, fn.index('if not character or not tool or not tool:IsA("Tool")'))
        block = fn[guard:fn.index('if not character or not tool or not tool:IsA("Tool")')]
        self.assertIn('return nil', block)


if __name__ == "__main__":
    unittest.main()
