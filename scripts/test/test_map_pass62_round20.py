"""Map audit pass 62 round 20: ZoneSoundscape reuses one folder and stop cleans all beds (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass62"


class MapPass62Round20(unittest.TestCase):
    def test_fix(self):
        z = ZS.read_text(encoding="utf-8")
        self.assertEqual(z.count('folder.Name = "HiddenGemsCinderBeds"'), 1)
        stop = z[z.index("function ZoneSoundscape.stop()"):z.index("function ZoneSoundscape.plays()")]
        self.assertIn("stop_all_beds()", stop)
        self.assertIn("beds = {}", stop)
        self.assertIn("for _, sound in beds do", stop)
        self.assertIn("TRIPS=5", (CAP / "zone-five-trips-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
