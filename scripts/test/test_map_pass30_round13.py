"""Map audit pass 30 round 13: BibleSweep.valueSteps treats a non-boolean fix flag as false (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round13(unittest.TestCase):
    def test_value_steps_fix_boolean_guard(self) -> None:
        for raw in pair("BibleSweep"):
            block = raw[raw.index('function BibleSweep.valueSteps('):raw.index('local function addRim(')]
            self.assertIn('if type(fix) ~= "boolean" then', block)
            self.assertLess(block.index('if type(fix) ~= "boolean" then'), block.index('local grid = {}'), block)
            self.assertIn('fix = false', block)
            self.assertLess(block.index('fix = false'), block.index('local grid = {}'), block)


if __name__ == "__main__":
    unittest.main()
