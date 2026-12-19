"""Map audit pass 27 round 2: HoleGrid.insideMine reads X and Z on a non-Vector3 (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round2(unittest.TestCase):
    def test_inside_mine_type_guard(self) -> None:
        for raw in pair("HoleGrid"):
            block = raw[raw.index("local function insideMine"):raw.index("local function slabAt")]
            self.assertIn('if typeof(at) ~= "Vector3" then', block)
            self.assertIn("return false", block)
            self.assertLess(block.index('if typeof(at) ~= "Vector3" then'), block.index("at.X >="))

if __name__ == "__main__":
    unittest.main()
