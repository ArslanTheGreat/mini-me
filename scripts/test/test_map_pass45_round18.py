"""Map audit pass 45 round 18: bough shrine base hung past the deck edge and fell to the ground (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass45Round18(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn("Vector3.new(4164.6, 33.8, 781.4)", s, str(p))
            self.assertIn("Vector3.new(4162.8, 33.8, 788.6)", s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
