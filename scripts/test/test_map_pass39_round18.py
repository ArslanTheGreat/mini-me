"""Map audit pass 39 round 18: Wallet.start watch rejects non-Player input."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Wallet.luau"
M = ROOT / "projects/hidden-gems/Server/Wallet.luau"


class MapPass39Round18(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function watch(player: Player)'):s.index('Players.PlayerAdded:Connect(watch)', s.index('local function watch(player: Player)'))]
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\t\treturn\n\t\tend', block, str(p))
            self.assertLess(block.index('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\t\treturn\n\t\tend'), block.index('if seen[player] then'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
