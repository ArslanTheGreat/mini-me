"""Pass 33 round 8: MineLife.healthOf clamps a finite out-of-range Mine_Health to MIN_HEALTH..MAX_HEALTH.

New in pass 33: pass 6 round 13 and pass 20 round 6 guarded NaN and infinity; a finite -50 or 1000 was returned raw."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round08Test(unittest.TestCase):
    def test_round_08_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function healthOf(player: Player): number"):code.index("local function hurt(player: Player, amount: number, from: Vector3)")]
        self.assertIn("if h < MineLife.MIN_HEALTH then", fn)
        self.assertIn("return MineLife.MIN_HEALTH", fn)
        self.assertIn("if h > MAX_HEALTH then", fn)
        self.assertIn("return MAX_HEALTH", fn)
        self.assertLess(fn.index("if math.abs(h) ~= math.huge then"), fn.index("if h < MineLife.MIN_HEALTH then"))
        self.assertLess(fn.index("if h < MineLife.MIN_HEALTH then"), fn.index("if h > MAX_HEALTH then"))


if __name__ == "__main__":
    unittest.main()
