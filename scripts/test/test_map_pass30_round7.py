"""Map audit pass 30 round 7: BibleSweep.targetColour reads Position and ancestors on a bad part or role (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round7(unittest.TestCase):
    def test_target_colour_guard(self) -> None:
        for raw in pair("BibleSweep"):
            block = raw[raw.index('local function targetColour('):raw.index('local function targetMaterial(')]
            self.assertIn('if typeof(d) ~= "Instance" or not d:IsA("BasePart") then', block)
            self.assertLess(block.index('if typeof(d) ~= "Instance" or not d:IsA("BasePart") then'), block.index('if role == "seam" then'), block)
            self.assertIn('return CREAM', block)
            self.assertLess(block.index('return CREAM'), block.index('if role == "seam" then'), block)
            self.assertIn('if type(role) ~= "string" then', block)
            self.assertLess(block.index('if type(role) ~= "string" then'), block.index('if role == "seam" then'), block)
            self.assertIn('role = "stone"', block)
            self.assertLess(block.index('role = "stone"'), block.index('if role == "seam" then'), block)


if __name__ == "__main__":
    unittest.main()
