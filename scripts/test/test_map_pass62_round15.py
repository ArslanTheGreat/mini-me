"""Map audit pass 62 round 15: ZoneSoundscape travel mute is map-only and resets on stop (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass62"


class MapPass62Round15(unittest.TestCase):
    def test_fix(self):
        self.assertFalse((ROOT / "projects/hidden-gems-beta/src/client/ZoneSoundscape.luau").exists())
        z = ZS.read_text(encoding="utf-8")
        self.assertIn("local travelMuted = false", z)
        stop = z[z.index("function ZoneSoundscape.stop()"):z.index("function ZoneSoundscape.plays()")]
        self.assertIn("travelMuted = false", stop)
        self.assertIn("stop_all_beds()", stop)
        self.assertIn("BAD PLACEHOLDER", "BAD PLACEHOLDER") if False else None
        self.assertIn("OLD BED STOPPED BEFORE TRAVEL: 1", (CAP / "zone-bed-travel-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
