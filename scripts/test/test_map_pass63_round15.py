"""Map audit pass 63 round 15: Bed restore uses stop_all_beds and map-only ZoneSoundscape (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round15(unittest.TestCase):
    def test_fix(self):
        self.assertFalse((ROOT / "projects/hidden-gems-beta/src/client/ZoneSoundscape.luau").exists())
        z = ZS.read_text(encoding="utf-8")
        self.assertIn("local function stop_all_beds()", z)
        self.assertIn("stop_all_beds()", z)
        self.assertIn("travelMuted = false", z)
        self.assertIn("BED_RESTORED_ONCE: 1", (CAP / "bed-refusal-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
