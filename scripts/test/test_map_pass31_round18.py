"""Map audit pass 31 round 18: HG_DeepGate.yawOf calls GetAttribute on a non-Instance gate (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round18(unittest.TestCase):
    def test_yaw_of_guard(self) -> None:
        raw = (SRC / "Top/HG_DeepGate.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function yawOf('):raw.index('local function finitePosition(')]
        self.assertIn('if typeof(gate) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(gate) ~= "Instance" then'), block.index('local raw = gate:GetAttribute("ArriveYaw")'), block)
        self.assertIn('return 0', block)
        self.assertLess(block.index('return 0'), block.index('local raw = gate:GetAttribute("ArriveYaw")'), block)


if __name__ == "__main__":
    unittest.main()
