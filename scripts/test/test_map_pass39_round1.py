"""Map audit pass 39 round 1: saveToast rejects a non-Player Instance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/DeepGates.luau"
M = ROOT / "projects/hidden-gems/Server/DeepGates.luau"


class MapPass39Round1(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function saveToast('):s.index('local function refreshZone(', s.index('local function saveToast('))]
            self.assertIn('if not player:IsA("Player") then\n\t\treturn\n\tend', block, str(p))
            self.assertLess(block.index('if not player:IsA("Player") then\n\t\treturn\n\tend'), block.index('local ok, Save = pcall(function()'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
