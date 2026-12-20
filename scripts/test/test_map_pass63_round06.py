"""Map audit pass 63 round 06: Edge probes record blocked, accepted, blocked (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round06(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "flood-edge-proof.log").read_text(encoding="utf-8")
        for probe in ("PROBE_7.99=blocked", "PROBE_8.00=accepted", "PROBE_8.01=blocked"):
            self.assertIn(probe, s)
        self.assertEqual(s.count("PROBE_"), 3)
        self.assertIn("CUES=1", s)
        self.assertIn("ACCEPTED_TRAVELS=1", s)


if __name__ == "__main__":
    unittest.main()
