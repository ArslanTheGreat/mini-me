"""Map audit pass 45 round 15: hidden down ramp sat off the landing stair line (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass45Round15(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn("CFrame.new(3760, (streetY + deckY) / 2 + 0.2, 963) * CFrame.Angles(rampAngle, 0, 0)", s, str(p))
            self.assertIn("CFrame.new(3760, rampMidY - 0.3 * math.cos(downAngle), 963.4 - 0.3 * math.sin(downAngle)) * CFrame.Angles(downAngle, 0, 0)", s, str(p))
            self.assertIn("math.sqrt(16.8 * 16.8 + rampRise * rampRise)", s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
