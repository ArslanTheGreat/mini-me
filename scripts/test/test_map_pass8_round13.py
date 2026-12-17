"""Pass 8 round 13: CuttingHouse.gradeNameFor uses a numeric core grade when gradeName is missing."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round15 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
CUTTING = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CuttingHouse.luau"

SPEC_GRADE = r"""
want(CuttingHouse.gradeNameFor({ tier = 1, grade = 3 }, 0) == "III", "numeric grade 3 pays as III")
want(CuttingHouse.gradeNameFor({ tier = 1, grade = 5 }, 1) == "V", "bonus clamps at V")
want(CuttingHouse.gradeNameFor({ tier = 1, gradeName = "II" }, 1) == "III", "named grade still lifts")
want(CuttingHouse.gradeNameFor({ tier = 1 }, 0) == "I", "missing grade defaults to I")
want(CuttingHouse.gradeNameFor({ tier = 1, gradeName = "", grade = 2 }, 0) == "II", "empty gradeName falls back to grade")
local shards, glimmer = CuttingHouse.rateFor({ tier = 1, grade = 3, fromKind = "seam" }, 0)
want(shards == 30, "grade 3 seam core rate is 30, got " .. tostring(shards))
want(glimmer == 3, "seam cut pays 3 Glimmer, got " .. tostring(glimmer))
print("PASS8 R13 GRADE OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.mining = base.MINING.read_text(encoding="utf-8")
        self.cutting = CUTTING.read_text(encoding="utf-8")
        self.grade = self.cutting[self.cutting.index("function CuttingHouse.gradeNameFor"):self.cutting.index("-- The rate for one core")]

    def test_numeric_grade_is_mapped_to_a_letter(self) -> None:
        self.assertIn("local name = core and core.gradeName", self.grade)
        self.assertIn('if type(name) ~= "string" or name == "" then', self.grade)
        self.assertIn("math.clamp(math.floor(tonumber(core and core.grade) or 1), 1, #letters)", self.grade)
        self.assertIn("name = letters[at] or \"I\"", self.grade)

    def test_grade_bonus_still_lifts_and_clamps(self) -> None:
        self.assertIn("local step = math.max(0, math.floor(tonumber(gradeBonus) or 0))", self.grade)
        self.assertIn("return letters[math.min(at + step, #letters)] or tostring(name)", self.grade)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        setup = base.SETUP.replace("__MINING_SOURCE__", self.mining.rstrip())
        setup = setup.replace("__CUTTING_SOURCE__", self.cutting.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cut813.spec.luau"
            path.write_text(base.SHIM + "\n" + setup + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_numeric_grade_names_and_rates_headless(self) -> None:
        self.run_spec(SPEC_GRADE, "PASS8 R13 GRADE OK")


if __name__ == "__main__":
    unittest.main()
