"""Map audit pass 27 round 12: RusticShapes.groundUnder accepts a non-number or non-finite point (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round12(unittest.TestCase):
    def test_shapes_ground_guard(self) -> None:
        for raw in pair("RusticShapes"):
            block = raw[raw.index("local function groundUnder"):raw.index("-- Every trunk")]
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number"', block)
            self.assertIn("x ~= x or z ~= z", block)
            self.assertIn("math.abs(x) == math.huge or math.abs(z) == math.huge", block)
            self.assertIn("return nil", block)

if __name__ == "__main__":
    unittest.main()
