"""Pass 52 round 20: PickaxeTiers module load guards malformed speed inputs before math.min."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeTiers.luau").read_text(encoding="utf-8"))
        fn = code[code.index("PickaxeTiers.tiers = {}"):code.index("PickaxeTiers.TARGET_STUDS")]
        speed = "local safeSpeed = row.speed"
        speed_guard = 'if type(safeSpeed) ~= "number" or safeSpeed ~= safeSpeed or safeSpeed <= 0 or math.abs(safeSpeed) == math.huge then'
        speed_reset = "row.speed = safeSpeed"
        max_guard = 'if type(Ladder.MAX_SPEED) ~= "number" or Ladder.MAX_SPEED ~= Ladder.MAX_SPEED or Ladder.MAX_SPEED <= 0 or math.abs(Ladder.MAX_SPEED) == math.huge then'
        max_reset = "Ladder.MAX_SPEED = 1.5"
        use = "speed = math.min(Ladder.MAX_SPEED, row.speed),"
        for s in (speed, speed_guard, speed_reset, max_guard, max_reset, use):
            self.assertIn(s, fn)
        self.assertLess(fn.index(speed), fn.index(speed_guard))
        self.assertLess(fn.index(speed_guard), fn.index(speed_reset))
        self.assertLess(fn.index(max_guard), fn.index(max_reset))
        self.assertLess(fn.index(max_reset), fn.index(use))


if __name__ == "__main__":
    unittest.main()
