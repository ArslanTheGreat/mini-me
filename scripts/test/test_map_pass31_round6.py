"""Map audit pass 31 round 6: FallRig.plate writes bad part properties (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round6(unittest.TestCase):
    def test_plate_guard(self) -> None:
        raw = (SRC / "FallRig.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function plate('):raw.index('function FallRig.build(')]
        self.assertIn('if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(position) ~= "Vector3" or typeof(colour) ~= "Color3" then', block)
        self.assertLess(block.index('if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(position) ~= "Vector3" or typeof(colour) ~= "Color3" then'), block.index('local p = Instance.new'), block)
        self.assertIn('return nil', block)
        self.assertLess(block.index('return nil'), block.index('local p = Instance.new'), block)


if __name__ == "__main__":
    unittest.main()
