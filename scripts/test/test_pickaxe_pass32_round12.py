"""Pass 32 round 12: PickaxeJuice.isRare refuses a non-number CONFIG.rareGrade before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.isRare(grade): boolean"):]
        guard = 'if type(PickaxeJuice.CONFIG.rareGrade) ~= "number" and type(PickaxeJuice.CONFIG.rareGrade) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("PickaxeJuice.CONFIG.rareGrade = nil", fn)
        read = "local rare = tonumber(PickaxeJuice.CONFIG.rareGrade)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
