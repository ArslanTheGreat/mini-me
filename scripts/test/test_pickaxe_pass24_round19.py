"""Pass 24 round 19: PhysicalMining.report floors a fractional Stage attribute."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round19Test(unittest.TestCase):
    def test_report_floors_stage(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PhysicalMining.report(seam: Model?): string"):code.index('return "hits by tier: "')]
        guard = "if stage ~= stage or math.abs(stage) == math.huge then"
        zero = "stage = 0"
        floor = "stage = math.floor(stage)"
        label = "STAGES[stage + 1]"
        for line in (guard, zero, floor, label):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(zero))
        self.assertLess(fn.index(zero), fn.index(floor))
        self.assertLess(fn.index(floor), fn.index(label))


if __name__ == "__main__":
    unittest.main()
