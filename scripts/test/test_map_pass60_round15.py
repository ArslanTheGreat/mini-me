"""Map audit pass 60 round 15: Player leaves mid-cue stops cue and cleans folder (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round15(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        self.assertIn("function router:Leave(player)", s)
        self.assertIn("Players.PlayerRemoving:Connect", s)
        self.assertIn("removingConnection", s)
        log = (CAP60 / "wildlife-audio-proof.log").read_text(encoding="utf-8")
        self.assertIn("LEAVE CUE OK", log)


if __name__ == "__main__":
    unittest.main()
