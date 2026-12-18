"""Pass 25 round 20: PhysicalMining.seededRoll sanitizes a non-finite seed."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function seededRoll(seed: number): (number, number)'):code.index('local function nextCoreRoll(): number')]
        lines = [
        'if type(seed) ~= "number" or seed ~= seed or math.abs(seed) == math.huge then',
        'seed = CORE_ROLL_SEED',
        'local x = math.floor(seed) % CORE_SEED_MAX',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
