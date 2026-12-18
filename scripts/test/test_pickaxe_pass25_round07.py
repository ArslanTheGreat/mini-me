"""Pass 25 round 7: Pickaxe.gripOffset refuses a non-Instance hand."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function Pickaxe.gripOffset(hand)'):code.index('local function r6GripBasis(): CFrame')]
        lines = [
        'if typeof(hand) ~= "Instance" then',
        'return Pickaxe.R6_HAND_OFFSET',
        'if hand and hand.Name == "Right Arm" then',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
