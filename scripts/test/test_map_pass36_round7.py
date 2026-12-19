"""Map audit pass 36 round 7: CuttingHouse.cut rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/CuttingHouse.luau"
M = ROOT / "projects/hidden-gems/Server/CuttingHouse.luau"


class MapPass36Round7(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('function CuttingHouse.cut(')
            block = s[a:s.index('local Wallet_ = Wallet()', a) + len('local Wallet_ = Wallet()')]
            guard = 'if typeof(player) == "Instance" and not player:IsA("Player") then\n\t\treturn false, "no player"\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local Mining = require(script.Parent:WaitForChild("MiningService"))'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
