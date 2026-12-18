"""Pass 25 round 10: PickaxeCarry.releaseUrgencyFor refuses a non-table RELEASE_URGENCY."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PickaxeCarry.releaseUrgencyFor(stage): number'):code.index('function PickaxeCarry.returnBlendFor(stage): number')]
        lines = [
        'if type(PickaxeCarry.RELEASE_URGENCY) ~= "table" then',
        'PickaxeCarry.RELEASE_URGENCY = {}',
        'local value = PickaxeCarry.RELEASE_URGENCY[n]',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
