"""Map audit pass 30 round 3: ToyPalette.classify reads Material and Name on a non-BasePart (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round3(unittest.TestCase):
    def test_classify_basepart_guard(self) -> None:
        for raw in pair("ToyPalette"):
            block = raw[raw.index('local function classify('):raw.index('local function apply(')]
            self.assertIn('if typeof(d) ~= "Instance" or not d:IsA("BasePart") then', block)
            self.assertLess(block.index('if typeof(d) ~= "Instance" or not d:IsA("BasePart") then'), block.index('local m = d.Material.Name'), block)
            self.assertIn('return "skip"', block)
            self.assertLess(block.index('return "skip"'), block.index('local m = d.Material.Name'), block)


if __name__ == "__main__":
    unittest.main()
