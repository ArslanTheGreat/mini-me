"""Map audit pass 31 round 19: HG_DeepGate.send calls GetAttribute on a non-Instance gate (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round19(unittest.TestCase):
    def test_send_guard(self) -> None:
        raw = (SRC / "Top/HG_DeepGate.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function send('):raw.index('if holder then')]
        self.assertIn('if typeof(gate) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(gate) ~= "Instance" then'), block.index('local targetName = gate:GetAttribute("Target")'), block)
        self.assertIn('return', block)
        self.assertLess(block.index('return'), block.index('local targetName = gate:GetAttribute("Target")'), block)


if __name__ == "__main__":
    unittest.main()
