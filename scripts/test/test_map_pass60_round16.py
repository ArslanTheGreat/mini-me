"""Map audit pass 60 round 16: Player leaves mid-cue proof stops and cleans (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round16(unittest.TestCase):
    def test_fix(self):
        s = (CAP60 / "wildlife-audio-proof.log").read_text(encoding="utf-8")
        self.assertIn("leftCueStopped=1", s)
        self.assertIn("leftFolderCleaned=1", s)


if __name__ == "__main__":
    unittest.main()
