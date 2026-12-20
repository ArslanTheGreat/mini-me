"""Map audit pass 60 round 20: Pass 59 Wildlife markers stay with pass 60 changes (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round20(unittest.TestCase):
    def test_fix(self):
        s = (CAP60 / "wildlife-audio-proof.log").read_text(encoding="utf-8")
        for needle in ("folders per player: 1", "duplicateSounds=0", "oldFolders=0", "warnings=1", "otherCuesPlay=1", "leftCueStopped=1", "leftFolderCleaned=1", "otherPlayerUnchanged=1"):
            self.assertIn(needle, s)
        self.assertIn("if state.sound and state.sound.Sync then", WL.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
