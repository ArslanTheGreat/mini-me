"""World pass 3 round 9: UndergroundLight BETA must reject non-finite cave zone attributes."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UndergroundLight.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "UndergroundLight.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class UndergroundLightFiniteBoxTest(unittest.TestCase):
    def test_zone_box_attributes_must_be_finite_points(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function finiteBoxPoint(")
            end = src.index("\nend", start) + 4
            block = src[start:end]
            self.assertIn("typeof(v) == \"Vector3\"", block, path)
            self.assertIn("v.X == v.X and v.Y == v.Y and v.Z == v.Z", block, path)
            self.assertIn("math.abs(v.X) ~= math.huge and math.abs(v.Y) ~= math.huge and math.abs(v.Z) ~= math.huge", block, path)
            self.assertIn("if finiteBoxPoint(lo) and finiteBoxPoint(hi) then", src, path)
            self.assertNotIn("if typeof(lo) == \"Vector3\" and typeof(hi) == \"Vector3\" then", src, path)

    def test_zone_box_still_uses_both_attributes(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn('workspace:GetAttribute(string.format("HG_%s_Min", name))', src, path)
            self.assertIn('workspace:GetAttribute(string.format("HG_%s_Max", name))', src, path)


if __name__ == "__main__":
    unittest.main()
