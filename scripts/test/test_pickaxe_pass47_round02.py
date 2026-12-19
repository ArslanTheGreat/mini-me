"""Pass 47 round 02: PickaxeJuice.isRare refuses a non-table CONFIG before reading rareGrade."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only(JUICE.read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.isRare(grade): boolean"):]
        guard = 'if type(PickaxeJuice.CONFIG) ~= "table" then'
        read = 'if type(PickaxeJuice.CONFIG.rareGrade) ~= "number" and type(PickaxeJuice.CONFIG.rareGrade) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return false", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
