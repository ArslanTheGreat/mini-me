"""Pass 19 round 7: PickaxeJuice.pitch sanitizes the pitch spread before the random roll."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round07Test(unittest.TestCase):
    def test_pitch_sanitizes_spread_bounds(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.pitch(): number"):code.index("function PickaxeJuice.hitPoints")]
        low = "local low = tonumber(c.soundPitchLow)"
        high = "local high = tonumber(c.soundPitchHigh)"
        lowfix = "if not low or low ~= low or math.abs(low) == math.huge then"
        highfix = "if not high or high ~= high or math.abs(high) == math.huge then"
        order = "if high < low then"
        ret = "return low + math.random() * (high - low)"
        for piece in (low, high, lowfix, highfix, order, ret):
            self.assertIn(piece, fn)
        self.assertLess(fn.index(low), fn.index(lowfix))
        self.assertLess(fn.index(high), fn.index(highfix))
        self.assertLess(fn.index(highfix), fn.index(order))
        self.assertLess(fn.index(order), fn.index(ret))


if __name__ == "__main__":
    unittest.main()
