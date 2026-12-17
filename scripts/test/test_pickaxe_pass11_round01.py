"""Pass 11 round 1: PickaxeJuice.isRare rejects an infinite grade."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round01Test(unittest.TestCase):
    def test_is_rare_rejects_infinite_grade(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.isRare(grade): boolean"):code.rindex("return PickaxeJuice")]
        self.assertIn("local g = tonumber(grade)", fn)
        self.assertIn("g ~= nil and g == g and g ~= math.huge and g ~= -math.huge and g >= PickaxeJuice.CONFIG.rareGrade", fn)


if __name__ == "__main__":
    unittest.main()
