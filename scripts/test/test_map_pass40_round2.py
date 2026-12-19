"""Map audit pass 40 round 2: DeepGates trigger rejects a non-Player Instance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/DeepGates.luau"
M = ROOT / "projects/hidden-gems/Server/DeepGates.luau"


class MapPass40Round2(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('prompt.Triggered:Connect(function(player: Player)'):s.index('travel(player, promptName)', s.index('prompt.Triggered:Connect(function(player: Player)'))]
            self.assertIn('if not player:IsA("Player") then\n\t\t\t\t\treturn\n\t\t\t\tend', block, str(p))
            self.assertLess(block.index('if not player:IsA("Player") then\n\t\t\t\t\treturn\n\t\t\t\tend'), block.index('local now = os.clock()'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
