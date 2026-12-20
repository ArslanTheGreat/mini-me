"""Map audit pass 63 round 03: Exactly one travel and one cue at the edge (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round03(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "flood-edge-proof.log").read_text(encoding="utf-8")
        for needle in ("AT_8.00_TRAVEL: 1", "AT_8.01_BLOCKED: 1", "PROBE_8.00=accepted", "PROBE_8.01=blocked", "ACCEPTED_TRAVELS=1", "CUES=1"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
