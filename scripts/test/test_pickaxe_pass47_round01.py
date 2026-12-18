"""Pass 47 round 01: PickaxeJuice.pitch refuses a non-table CONFIG before reading pitch bounds."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only(JUICE.read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.pitch(): number"):code.index("function PickaxeJuice.hitPoints")]
        guard = 'if type(PickaxeJuice.CONFIG) ~= "table" then'
        read = "local rawLow, rawHigh = c.soundPitchLow, c.soundPitchHigh"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return 0.92", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
