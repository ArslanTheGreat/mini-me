"""Pass 51 round 07: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        start = code.index("function PickaxeCarry.isSwinging(character): boolean")
        end = code.index("function PickaxeCarry.targetFor")
        fn = code[start:end]
        guard = 'if type(PickaxeCarry.COMBO_PHASE_ATTR) ~= "string" then'
        reset = 'PickaxeCarry.COMBO_PHASE_ATTR = "HG_ComboPhase"'
        read = "return character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR) == PickaxeCarry.COMBO_ACTIVE"
        for s in (guard, reset, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(reset, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
