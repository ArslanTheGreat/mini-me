"""Pass 33 round 7: MineLife.hurt skips the flat zero push so a purely vertical hit cannot become a NaN knockback.

New in pass 33: pass 22 round 5 guarded non-finite inputs; a finite origin directly above or below the hit still made (0,0,0).Unit."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function hurt(player: Player, amount: number, from: Vector3)"):code.index("local function resetVitals")]
        self.assertIn("local flatPush = Vector3.new(push.X, 0, push.Z)", fn)
        self.assertIn("if flatPush.Magnitude < 0.1 then", fn)
        self.assertIn("flatPush = Vector3.new(0, 0, 1)", fn)
        self.assertIn("push = flatPush.Unit * 26 + Vector3.new(0, 9, 0)", fn)
        self.assertLess(fn.index("local flatPush"), fn.index("flatPush.Unit"))


if __name__ == "__main__":
    unittest.main()
