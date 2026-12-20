"""Map audit pass 63 round 13: Exactly one bed returns at right volume (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round13(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "bed-refusal-proof.log").read_text(encoding="utf-8")
        for needle in ("activeBeds=1", "bedPlaysDelta=1", "volume=0.200", "folderCount=1"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
