"""Map audit pass 40 round 20: Save.save rejects a non-Player before sessions."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Save.luau"
M = ROOT / "projects/hidden-gems/Server/Save.luau"


class MapPass40Round20(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Save.save(player)'):s.index('-- The retry worker.', s.index('function Save.save(player)'))]
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn false\n\tend', block, str(p))
            self.assertLess(block.index('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn false\n\tend'), block.index('local s = sessions[player]'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
