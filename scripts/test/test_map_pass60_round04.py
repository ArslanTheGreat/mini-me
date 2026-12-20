"""Map audit pass 60 round 04: TravelDoors fast retry no double play (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round04(unittest.TestCase):
    def test_fix(self):
        s = (CAP60 / "traveldoors-headless-proof.log").read_text(encoding="utf-8")
        self.assertIn("FAST RETRY NO DOUBLE PLAY: 1", s)
        self.assertIn("PassSoundPlays=1", s)


if __name__ == "__main__":
    unittest.main()
