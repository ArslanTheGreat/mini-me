"""Map audit pass 62 round 03: Respawn door works first try (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass62"


class MapPass62Round03(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "traveldoors-death-proof.log").read_text(encoding="utf-8")
        for needle in ("FIRST TRY AFTER RESPAWN OK: 1", "travelsAfterRespawn=1", "respawnSoundPlays=1"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
