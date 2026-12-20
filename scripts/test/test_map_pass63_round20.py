"""Map audit pass 63 round 20: Combined real proof log shows all four targets (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round20(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "real-proof.log").read_text(encoding="utf-8")
        for needle in ("PASS63 FLOOD COOLDOWN EDGE PROOF OK", "PASS63 TWO DOOR REFUSAL PROOF OK", "PASS63 BED REFUSAL PROOF OK", "PASS63 DEATH MUTED PROOF OK"):
            self.assertIn(needle, s)
        self.assertIn("PROBE_8.00=accepted", s)
        self.assertIn("OTHER_DOOR_WORKS: 1", s)
        self.assertIn("activeBeds=1", s)
        self.assertIn("FIRST_PRESS_CUES=1", s)


if __name__ == "__main__":
    unittest.main()
