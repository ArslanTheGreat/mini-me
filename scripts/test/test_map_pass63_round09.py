"""Map audit pass 63 round 09: Other door works straight away with one travel and cue (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round09(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "two-door-refusal-proof.log").read_text(encoding="utf-8")
        for needle in ("OTHER_DOOR_WORKS: 1", "OTHER_DOOR_TRAVELS=1", "OTHER_DOOR_CUES=1", "refusedDoorCues=0"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
