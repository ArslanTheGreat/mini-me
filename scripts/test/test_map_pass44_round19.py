"""Map audit pass 44 round 19: rope bridge deck and slats meet the terrace top (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass44Round19(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function ropeBridge"):s.index("function Look.heights")]
            self.assertNotIn('part("Bridge deck", cf, deckSize', block, str(p))
            self.assertIn('part("Bridge deck", cf * CFrame.new(0, 0.2, 0), deckSize, P.timberMid, M.WoodPlanks, bridge)', block, str(p))
            self.assertNotIn("CFrame.new(0, 0.32, slatZ)", block, str(p))
            self.assertIn('part("Bridge slat", cf * CFrame.new(0, 0.52, slatZ), Vector3.new(6, 0.14, 0.6)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
