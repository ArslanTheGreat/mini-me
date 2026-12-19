"""Map audit pass 30 round 6: BibleSweep.roleOf reads Material and Name on a non-BasePart (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round6(unittest.TestCase):
    def test_role_of_basepart_guard(self) -> None:
        for raw in pair("BibleSweep"):
            block = raw[raw.index('local function roleOf('):raw.index('local function targetColour(')]
            self.assertIn('if typeof(d) ~= "Instance" or not d:IsA("BasePart") then', block)
            self.assertLess(block.index('if typeof(d) ~= "Instance" or not d:IsA("BasePart") then'), block.index('local m = d.Material.Name'), block)
            self.assertIn('return "stone"', block)
            self.assertLess(block.index('return "stone"'), block.index('local m = d.Material.Name'), block)


if __name__ == "__main__":
    unittest.main()
