"""Pass 26 round 19: PickaxeCarry.isSwinging refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round19Test(unittest.TestCase):
    def test_round_19_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.isSwinging(character): boolean"):code.index("function PickaxeCarry.targetFor")]
        for line in ['if not character then', 'return false', 'if typeof(character) ~= "Instance" then']:
            self.assertIn(line, fn)
        guard = 'if typeof(character) ~= "Instance" then'
        self.assertLess(fn.index("if not character then"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("character:GetAttribute(\"HG_SwingDone\")"))


if __name__ == "__main__":
    unittest.main()
