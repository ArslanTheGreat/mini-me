"""Pass 15 round 20: GradeLabel.of returns the text 'nan' or 'inf' for a non-finite numeric grade."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared/GradeLabel.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.fn = self.raw[self.raw.index("function GradeLabel.of("):self.raw.index("-- Pass 146")]

    def test_of_has_finite_guard_in_number_branch(self) -> None:
        fn = self.fn
        self.assertIn("if number ~= number or number == math.huge or number == -math.huge then", fn)
        self.assertIn('return "I"', fn)
        self.assertLess(fn.index("if number ~= number"), fn.index("return tostring(math.floor(number))"))

    def test_of_simulation_non_finite_falls_back(self) -> None:
        self.assertIn("number ~= number or number == math.huge or number == -math.huge", self.fn)

        def of(core):
            if not isinstance(core, dict):
                return "I"
            name = core.get("gradeName")
            if isinstance(name, str) and name != "":
                return name
            number = core.get("grade")
            if isinstance(number, (int, float)):
                if isinstance(number, float) and (math.isnan(number) or math.isinf(number)):
                    return "I"
                return str(math.floor(number))
            if isinstance(number, str) and number != "":
                return number
            return "I"

        self.assertEqual("IV", of({"gradeName": "IV"}))
        self.assertEqual("I", of({"grade": float("nan")}))
        self.assertEqual("I", of({"grade": float("inf")}))

    def test_of_simulation_keeps_number_and_string(self) -> None:
        self.assertIn("if number ~= number", self.fn)

        def of(core):
            name = core.get("gradeName")
            if isinstance(name, str) and name != "":
                return name
            number = core.get("grade")
            if isinstance(number, (int, float)):
                if isinstance(number, float) and (math.isnan(number) or math.isinf(number)):
                    return "I"
                return str(math.floor(number))
            if isinstance(number, str) and number != "":
                return number
            return "I"

        self.assertEqual("3", of({"grade": 3}))
        self.assertEqual("2", of({"grade": 2.9}))
        self.assertEqual("I", of({"gradeName": "", "grade": float("nan")}))
        self.assertEqual("4", of({"grade": "4"}))


if __name__ == "__main__":
    unittest.main()
