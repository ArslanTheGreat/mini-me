"""Pass 25 round 9: PickaxeCarry.swingDropFor refuses a non-table SWING_DROP."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PickaxeCarry.swingDropFor(stage): number'):code.index('function PickaxeCarry.swingLeanFor(stage): number')]
        lines = [
        'if type(PickaxeCarry.SWING_DROP) ~= "table" then',
        'PickaxeCarry.SWING_DROP = {}',
        'local value = PickaxeCarry.SWING_DROP[n]',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
