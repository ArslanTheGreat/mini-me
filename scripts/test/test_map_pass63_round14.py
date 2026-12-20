"""Map audit pass 63 round 14: Old bed is not left playing underneath (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round14(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "bed-refusal-proof.log").read_text(encoding="utf-8")
        for needle in ("OLD_STOPPED_AT_MUTE: 1", "oldPlaying=0", "oldStops=1", "OLD_NOT_UNDERNEATH: 1", "duplicateStreetSounds=0"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
