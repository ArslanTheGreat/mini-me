"""Pass 47 round 14: PickaxeLadder.speedFor refuses a non-finite or non-positive MAX_SPEED."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LADDER = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round14Test(unittest.TestCase):
    def test_round_14_guard(self) -> None:
        code = code_only(LADDER.read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeLadder.speedFor(pick: number): number"):code.index("function PickaxeLadder.gapFor(pick: number): number")]
        guard = 'if type(PickaxeLadder.MAX_SPEED) ~= "number" or PickaxeLadder.MAX_SPEED ~= PickaxeLadder.MAX_SPEED or PickaxeLadder.MAX_SPEED <= 0 or math.abs(PickaxeLadder.MAX_SPEED) == math.huge then'
        read = "return math.min(PickaxeLadder.MAX_SPEED, row.speed)"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("PickaxeLadder.MAX_SPEED = 1.5", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
