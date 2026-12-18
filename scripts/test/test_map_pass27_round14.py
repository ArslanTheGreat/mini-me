"""Map audit pass 27 round 14: RusticForms.trees calls raw seed and spotsFor functions (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round14(unittest.TestCase):
    def test_forms_trees_spots_guard(self) -> None:
        for raw in pair("RusticForms"):
            block = raw[raw.index("function Forms.trees()"):raw.index("function Forms.rocks()")]
            self.assertIn('local made = if type(TreeSpots.seed) == "function" then TreeSpots.seed() else 0', block)
            self.assertIn('local spotList = if type(TreeSpots.spotsFor) == "function" then TreeSpots.spotsFor("RusticForms") else nil', block)
            self.assertIn("local spots = if type(spotList) == \"table\" then spotList else {}", block)
            self.assertNotIn("local made = TreeSpots.seed()", block)

if __name__ == "__main__":
    unittest.main()
