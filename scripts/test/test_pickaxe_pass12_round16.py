"""Pass 12 round 16: PickaxeCarry.step restores and clears on a broken character or tool state."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round16Test(unittest.TestCase):
    def test_step_cleans_broken_character_or_tool_state(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.step"):code.index("local bound = false")]
        block = fn[fn.index("if not character or not tool then"):fn.index("local joint = resolve(st)")]
        self.assertIn("restore(st)", block)
        self.assertIn("clearAttributes(character, tool)", block)
        self.assertIn("state = nil", block)
        self.assertLess(block.index("restore(st)"), block.index("state = nil"))
        self.assertLess(block.index("clearAttributes(character, tool)"), block.index("state = nil"))


if __name__ == "__main__":
    unittest.main()
