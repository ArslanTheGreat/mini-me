"""Map audit pass 39 round 2: travel rejects a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/DeepGates.luau"
M = ROOT / "projects/hidden-gems/Server/DeepGates.luau"


class MapPass39Round2(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function travel('):s.index('function DeepGates.start()', s.index('local function travel('))]
            self.assertIn('if character ~= nil and typeof(character) ~= "Instance" then\n\t\treturn\n\tend', block, str(p))
            self.assertLess(block.index('if character ~= nil and typeof(character) ~= "Instance" then\n\t\treturn\n\tend'), block.index('local root = character and character:FindFirstChild("HumanoidRootPart")'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
