"""Map audit pass 27 round 11: RusticShapes treats a non-boolean HG_TreeSpot attribute as a spot (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round11(unittest.TestCase):
    def test_shapes_spot_boolean(self) -> None:
        for raw in pair("RusticShapes"):
            self.assertEqual(2, raw.count('GetAttribute("HG_TreeSpot") == true'))
            self.assertNotIn('spot:IsA("BasePart") and spot:GetAttribute("HG_TreeSpot") then', raw)

if __name__ == "__main__":
    unittest.main()
