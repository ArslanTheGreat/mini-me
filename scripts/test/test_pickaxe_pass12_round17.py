"""Pass 12 round 17: PickaxeCarry.step clears stale flags when the grip joint is missing."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round17Test(unittest.TestCase):
    def test_step_clears_stale_flags_on_missing_joint(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.step"):code.index("local bound = false")]
        block = fn[fn.index("if not joint then"):fn.index("local target = PickaxeCarry.targetFor")]
        self.assertIn("restore(st)", block)
        self.assertIn("clearAttributes(character, tool)", block)
        self.assertIn("if tool.Parent ~= character or not character.Parent then", block)
        self.assertLess(block.index("restore(st)"), block.index("if tool.Parent ~= character or not character.Parent then"))
        self.assertLess(block.index("clearAttributes(character, tool)"), block.index("if tool.Parent ~= character or not character.Parent then"))


if __name__ == "__main__":
    unittest.main()
