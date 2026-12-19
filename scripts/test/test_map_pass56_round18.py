"""Map audit pass 56 round 18: RusticLook flicker stores negative or huge brightness base (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau", ROOT / "projects/hidden-gems/Server/RusticLook.luau"]

class MapPass56Round18(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('base = math.clamp(base, 0, 20)', s, str(p))
            self.assertIn('speed = math.clamp(speed, 0, 100)', s, str(p))
            self.assertIn('phase = math.clamp(phase, -1000, 1000)', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
