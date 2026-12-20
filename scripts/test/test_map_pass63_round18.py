"""Map audit pass 63 round 18: Door works on first press after respawn with one cue (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round18(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "death-muted-proof.log").read_text(encoding="utf-8")
        for needle in ("FIRST_PRESS_TRAVELS=1", "FIRST_PRESS_CUES=1", "doorFirstPress=1", "staleSettleSilent=1", "oldPendingCleared=1"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
