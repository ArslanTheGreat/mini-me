"""Pass 36 round 3: PickaxeSwing.playR6 refuses a non-number dt before tonumber"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round03Test(unittest.TestCase):
    def test_round_03_swing_dt(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.play("):code.index("function PickaxeSwing.stop(character)")]
        guard = 'if type(dt) ~= "number" and type(dt) ~= "string" then'
        self.assertIn(guard, fn)
        block = fn[fn.index(guard):]
        self.assertIn("dt = 0", block)
        self.assertLess(fn.index(guard), fn.index("local step = tonumber(dt)"))
        self.assertLess(fn.index("local step = tonumber(dt)"), fn.index("if not step or step ~= step or step < 0 then"))


if __name__ == "__main__":
    unittest.main()
