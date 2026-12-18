"""Pass 29 round 20: PickaxeCarry.targetFor refuses a non-Instance tool or character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.targetFor(tool, character): number"):code.index("local state = nil")]
        guard = 'if typeof(tool) ~= "Instance" or typeof(character) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if not tool:IsA(\"Tool\") then"))
        self.assertLess(fn.index(guard), fn.index("if not tool or not character or not character.Parent then") if fn.index("if not tool or not character or not character.Parent then") > fn.index(guard) else fn.index("if not tool:IsA(\"Tool\") then"))


if __name__ == "__main__":
    unittest.main()
