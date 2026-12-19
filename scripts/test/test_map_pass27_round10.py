"""Map audit pass 27 round 10: RusticShapes.spotTrunk reads X/Z on a non-Vector3 spot position (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round10(unittest.TestCase):
    def test_shapes_spot_trunk_guard(self) -> None:
        for raw in pair("RusticShapes"):
            block = raw[raw.index("local function spotTrunk"):raw.index("-- The cliff gardens")]
            self.assertIn('if typeof(spotPosition) ~= "Vector3" then', block)
            self.assertIn("return best", block)
            self.assertIn('GetAttribute("HG_SpotId") == spotName', block)
            self.assertLess(block.index('if typeof(spotPosition) ~= "Vector3" then'), block.index("spotPosition.X"))

if __name__ == "__main__":
    unittest.main()
