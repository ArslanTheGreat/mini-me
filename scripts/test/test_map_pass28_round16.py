"""Map audit pass 28 round 16: RusticForms.seed multiplies non-number or non-finite x/z (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round16(unittest.TestCase):
    def test_forms_seed_guard(self) -> None:
        for raw in pair("RusticForms"):
            block = raw[raw.index("local function seed(x, z)"):raw.index("local function isGreen(c)")]
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number"', block)
            self.assertIn("x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then", block)
            self.assertIn("return 0", block)
            self.assertLess(block.index("return 0"), block.index("x * 7.3 + z * 11.7"))


if __name__ == "__main__":
    unittest.main()
