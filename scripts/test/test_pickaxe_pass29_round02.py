"""Pass 29 round 2: PickaxeJuice.isRare rejects invalid grades and sanitizes rareGrade."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.isRare(grade): boolean"):]
        self.assertIn('if type(grade) ~= "number" and type(grade) ~= "string" then', fn)
        self.assertIn("if not g or g ~= g or math.abs(g) == math.huge then", fn)
        self.assertIn("rare = 4", fn)
        self.assertLess(fn.index("if type(grade) ~= \"number\""), fn.index("local g = tonumber(grade)"))
        self.assertLess(fn.index("if not g or g ~= g"), fn.index("return g >= rare"))


if __name__ == "__main__":
    unittest.main()
