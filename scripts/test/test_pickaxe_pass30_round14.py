"""Pass 30 round 14: PickaxeJuice.pitch refuses non-number pitch bounds."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round14Test(unittest.TestCase):
    def test_round_14_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.pitch(): number"):code.index("function PickaxeJuice.hitPoints")]
        guard = 'if type(rawLow) ~= "number" and type(rawLow) ~= "string" then'
        self.assertIn("local rawLow, rawHigh = c.soundPitchLow, c.soundPitchHigh", fn)
        self.assertIn(guard, fn)
        self.assertIn('c = { soundPitchLow = rawLow, soundPitchHigh = rawHigh }', fn)
        self.assertLess(fn.index(guard), fn.index("local low = tonumber(c.soundPitchLow)"))


if __name__ == "__main__":
    unittest.main()
