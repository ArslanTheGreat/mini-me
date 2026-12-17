"""Pass 12 round 1: PickaxeCarry.isSwinging rejects a non-finite or invalid swing frame."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round01Test(unittest.TestCase):
    def test_is_swinging_rejects_invalid_frame_attribute(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.isSwinging(character): boolean"):code.index("local function toolIn")]
        self.assertIn('local frame = character:GetAttribute(PickaxeCarry.SWING_FRAME_ATTR)', fn)
        self.assertIn('if type(frame) == "number" and frame == frame and frame >= 0 and frame ~= math.huge then', fn)
        self.assertIn('if character:GetAttribute(PickaxeCarry.SWING_FRAME_ATTR) ~= nil then', fn)
        self.assertLess(fn.index("local frame = character:GetAttribute"), fn.index("return character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR)"))


if __name__ == "__main__":
    unittest.main()
