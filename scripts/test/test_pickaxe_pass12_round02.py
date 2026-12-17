"""Pass 12 round 2: PickaxeCarry.isSwinging ends when HG_SwingDone is true."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round02Test(unittest.TestCase):
    def test_is_swinging_ends_on_done_attribute(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.isSwinging(character): boolean"):code.index("local function toolIn")]
        self.assertIn('if character:GetAttribute("HG_SwingDone") == true then', fn)
        self.assertLess(fn.index('if character:GetAttribute("HG_SwingDone") == true then'), fn.index('if character:GetAttribute(PickaxeCarry.SWING_FRAME_ATTR) ~= nil then'))
        done = fn[fn.index('if character:GetAttribute("HG_SwingDone") == true then'):]
        self.assertIn('return false', done[:done.index('if character:GetAttribute(PickaxeCarry.SWING_FRAME_ATTR)')])


if __name__ == "__main__":
    unittest.main()
