"""Pass 26 round 13: PickaxeIK.clear refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round13Test(unittest.TestCase):
    def test_round_13_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeIK.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeIK.clear(character)"):code.index("return PickaxeIK")]
        for line in ['if typeof(character) ~= "Instance" then', 'return']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(character) ~= "Instance" then')
        self.assertLess(guard, fn.index('local root = character:FindFirstChild'))
        block = fn[guard:fn.index('local root = character:FindFirstChild')]
        self.assertIn('return', block)


if __name__ == "__main__":
    unittest.main()
