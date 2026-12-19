"""Map audit pass 41 round 5: RusticLook rope bridge slats span the full deck length."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass41Round5(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local slatCount = math.max(1, math.floor(length / 8))", s, str(p))
            self.assertIn("local slatZ = -length / 2 + (length * i) / slatCount", s, str(p))
            self.assertIn('part("Bridge slat", cf * CFrame.new(0, 0.52, slatZ)', s, str(p))
            self.assertNotIn("-length / 2 + i * 8", s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
