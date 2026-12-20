"""Map audit pass 63 round 17: Respawn standing bed comes back once at right volume (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round17(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "death-muted-proof.log").read_text(encoding="utf-8")
        for needle in ("RESPAWN_BED_ONCE: 1", "respawnBedPlays=1", "respawnActiveBeds=1", "respawnVolume=0.200", "mutedDuringDeath=1"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
