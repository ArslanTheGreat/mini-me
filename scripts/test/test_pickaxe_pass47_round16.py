"""Pass 47 round 16: PickaxeLadder.gapFor refuses non-finite or non-positive gap bounds."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LADDER = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only(LADDER.read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeLadder.gapFor(pick: number): number"):code.index("function PickaxeLadder.clipFor")]
        base_guard = 'if type(PickaxeLadder.GAP_BASE) ~= "number" or PickaxeLadder.GAP_BASE ~= PickaxeLadder.GAP_BASE or PickaxeLadder.GAP_BASE <= 0 or math.abs(PickaxeLadder.GAP_BASE) == math.huge then'
        min_guard = 'if type(PickaxeLadder.GAP_MIN) ~= "number" or PickaxeLadder.GAP_MIN ~= PickaxeLadder.GAP_MIN or PickaxeLadder.GAP_MIN <= 0 or math.abs(PickaxeLadder.GAP_MIN) == math.huge then'
        read = "local raw = PickaxeLadder.GAP_BASE / math.max(0.01, row.speed)"
        self.assertIn(base_guard, fn)
        self.assertIn(min_guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(base_guard), fn.index(min_guard))
        self.assertLess(fn.index(min_guard), fn.index(read))
        self.assertIn("PickaxeLadder.GAP_BASE = 0.900", fn[fn.index(base_guard):fn.index(min_guard)])
        self.assertIn("PickaxeLadder.GAP_MIN = 0.70", fn[fn.index(min_guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
