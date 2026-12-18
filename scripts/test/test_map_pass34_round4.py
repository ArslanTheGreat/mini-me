"""Map audit pass 34 round 4: RusticForms.buildTree trusts bad centre, scale, parent or spot name (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round4(unittest.TestCase):
    def test_forms_build_tree_guard(self) -> None:
        for raw in pair("RusticForms"):
            block = raw[raw.index('local function buildTree(centre, scale, dead, parent, s, spotName)'):raw.index('local HIDE_RADIUS = 26')]
            self.assertIn('if typeof(centre) ~= "Vector3" or type(scale) ~= "number"', block)
            self.assertLess(block.index('if typeof(centre) ~= "Vector3" or type(scale) ~= "number"'), block.index('local h = (dead and 14 or 20) * scale'), block)
            self.assertIn('return', block)
            self.assertLess(block.index('return'), block.index('local h = (dead and 14 or 20) * scale'), block)


if __name__ == "__main__":
    unittest.main()
