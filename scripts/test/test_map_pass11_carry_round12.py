"""Pass 11 carry round 12: CuttingHouse.gradeNameFor falls back to numeric grade for unknown names."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CuttingHouse.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound12(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.grade = raw[raw.index("function CuttingHouse.gradeNameFor"):raw.index("-- The rate for one core")]

    def test_unknown_or_invalid_name_uses_numeric_grade(self) -> None:
        self.assertIn("local at = nil", self.grade)
        self.assertIn("if not at then", self.grade)
        self.assertIn("at = math.clamp(math.floor(tonumber(core and core.grade) or 1), 1, #letters)", self.grade.split("if not at then", 1)[1])
        self.assertNotIn("local at = 1", self.grade)

    def test_grade_name_for_unknown_name(self) -> None:
        letters = ["I", "II", "III", "IV", "V"]

        def grade_name_for(core, bonus: int) -> str:
            name = core.get("gradeName")
            if not isinstance(name, str) or name == "":
                a = max(1, min(len(letters), int(core.get("grade") or 1)))
                name = letters[a - 1]
            a = next((i + 1 for i, v in enumerate(letters) if v == str(name)), None)
            if not a:
                a = max(1, min(len(letters), int(core.get("grade") or 1)))
            step = max(0, int(bonus or 0))
            return letters[min(a + step, len(letters)) - 1]

        self.assertEqual("IV", grade_name_for({"gradeName": "VII", "grade": 4}, 0))
        self.assertEqual("V", grade_name_for({"gradeName": "VII", "grade": 4}, 1))
        self.assertEqual("III", grade_name_for({"gradeName": "II", "grade": 4}, 1))
        self.assertEqual("I", grade_name_for({"gradeName": "bogus"}, 0))


if __name__ == "__main__":
    unittest.main()
