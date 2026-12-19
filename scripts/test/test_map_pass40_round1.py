"""Map audit pass 40 round 1: DeepGates.start normalises a bad MaxActivationDistance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/DeepGates.luau"
M = ROOT / "projects/hidden-gems/Server/DeepGates.luau"


class MapPass40Round1(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function DeepGates.start()'):s.index('DeepGates.ROUTES = ROUTES', s.index('function DeepGates.start()'))]
            self.assertIn('if type(prompt.MaxActivationDistance) == "number" and prompt.MaxActivationDistance == prompt.MaxActivationDistance and math.abs(prompt.MaxActivationDistance) ~= math.huge and prompt.MaxActivationDistance < 12 then', block, str(p))
            self.assertLess(block.index('if type(prompt.MaxActivationDistance) == "number" and prompt.MaxActivationDistance == prompt.MaxActivationDistance and math.abs(prompt.MaxActivationDistance) ~= math.huge and prompt.MaxActivationDistance < 12 then'), block.index('prompt.Triggered:Connect(function(player: Player)'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
