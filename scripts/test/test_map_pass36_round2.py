"""Map audit pass 36 round 2: Triggered handler rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/DeepGates.luau"
M = ROOT / "projects/hidden-gems/Server/DeepGates.luau"


class MapPass36Round2(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('prompt.Triggered:Connect(function(player: Player)')
            block = s[a:s.index('travel(player, promptName)', a) + len('travel(player, promptName)')]
            guard = 'if typeof(player) ~= "Instance" then\n\t\t\t\t\treturn\n\t\t\t\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local now = os.clock()'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
