"""Pass 34 round 6: PickaxeJuiceClient.floatNumber refuses non-number numberRise"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round06Test(unittest.TestCase):
    def test_round_06_number_rise(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function floatNumber(at: Vector3, points: number, critical: boolean)"):code.index("local function bannerWidth(): number")]
        guard = 'if type(rawNumberRise) ~= "number" and type(rawNumberRise) ~= "string" then'
        self.assertIn('local rawNumberRise = rawget(CONFIG, "numberRise")', fn)
        self.assertIn(guard, fn)
        self.assertIn('CONFIG["numberRise"] = nil', fn)
        read = "local numberRise = tonumber(CONFIG.numberRise) or 2.4"
        self.assertIn(read, fn)
        self.assertLess(fn.index("rawNumberRise"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
