"""Pass 47 round 15: PickaxeLadder.gapFor refuses a missing row or non-positive speed."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LADDER = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only(LADDER.read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeLadder.gapFor(pick: number): number"):code.index("function PickaxeLadder.clipFor")]
        guard = 'if type(row) ~= "table" or type(row.speed) ~= "number" or row.speed ~= row.speed or row.speed <= 0 or math.abs(row.speed) == math.huge then'
        read = "local raw = PickaxeLadder.GAP_BASE / math.max(0.01, row.speed)"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return PickaxeLadder.GAP_BASE", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
