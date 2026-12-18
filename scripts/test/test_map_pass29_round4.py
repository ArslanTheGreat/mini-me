"""Map audit pass 29 round 4: CuttingHouse.gradeNameFor trusts non-table core and gradeNames (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round4(unittest.TestCase):
    def test_grade_name_table_guards(self) -> None:
        for raw in pair("CuttingHouse"):
            block = raw[raw.index("function CuttingHouse.gradeNameFor(core, gradeBonus)"):raw.index("-- The rate for one core")]
            self.assertIn('if type(raw) == "table" and #raw > 0 then raw else', block)
            self.assertIn('if type(core) == "table" and core.gradeName ~= nil then core.gradeName else "I"', block)
            self.assertLess(block.index('type(raw) == "table"'), block.index("ipairs(letters)"), block)

if __name__ == "__main__":
    unittest.main()
