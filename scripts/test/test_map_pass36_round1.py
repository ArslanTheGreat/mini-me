"""Map audit pass 36 round 1: saveToast rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/DeepGates.luau"
M = ROOT / "projects/hidden-gems/Server/DeepGates.luau"


class MapPass36Round1(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('local function saveToast(')
            block = s[a:s.index('local function refreshZone(', a) + len('local function refreshZone(')]
            guard = 'if typeof(player) ~= "Instance" or type(text) ~= "string" then\n\t\treturn\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local ok, Save = pcall(function()'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
