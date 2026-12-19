"""Map audit pass 27 round 3: HoleGrid.slabAt indexes raw point, parent and region name (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round3(unittest.TestCase):
    def test_slab_at_guard(self) -> None:
        for raw in pair("HoleGrid"):
            block = raw[raw.index("local function slabAt"):raw.index("local started = false")]
            self.assertIn('if typeof(at) ~= "Vector3" or typeof(parent) ~= "Instance" then', block)
            self.assertIn("return false", block)
            self.assertIn('local regionName = if type(folderName) == "string" then folderName else ""', block)
            self.assertIn('p.Name = regionName == "timber" and "Timber floor" or "Tier floor"', block)
            self.assertNotIn("folderName == \"timber\"", raw[raw.index("local function slabAt"):raw.index("local started = false")])

if __name__ == "__main__":
    unittest.main()
