"""Map audit pass 37 round 17: Save.toast rejects bad player or non-string text."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Save.luau"
M = ROOT / "projects/hidden-gems/Server/Save.luau"


class MapPass37Round17(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") or type(text) ~= "string" then\n\t\treturn\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(player) ~= "Instance" or not player:IsA("Player") or type(text) ~= "string" then\n\t\treturn\n\tend'), s.index("player:SetAttribute('BETA_Toast', text)"), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
