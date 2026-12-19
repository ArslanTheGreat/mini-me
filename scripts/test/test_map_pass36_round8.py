"""Map audit pass 36 round 8: Wallet.ensure rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Wallet.luau"
M = ROOT / "projects/hidden-gems/Server/Wallet.luau"


class MapPass36Round8(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('function Wallet.ensure(')
            block = s[a:s.index('local p = Save().profile(player)', a) + len('local p = Save().profile(player)')]
            term = 'exp' if 'shards = 0, exp = 0, lumen = 0' in s else 'glimmer'
            guard = 'if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn { shards = 0, ' + term + ' = 0, lumen = 0 }\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local p = Save().profile(player)'), str(p))
        # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
