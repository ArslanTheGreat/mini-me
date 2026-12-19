"""Map audit pass 59 round 17 (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP58 = ROOT / "captures/map-audit-pass58"
CAP59 = ROOT / "captures/map-audit-pass59"


class MapPass59Round17(unittest.TestCase):
    def test_fix(self):
        s = TD.read_text(encoding="utf-8")
        self.assertIn("rollOff = 48", s)
        self.assertIn("passSound.Parent = rift", s)
        self.assertIn("passSound.RollOffMinDistance = 12", s)
        self.assertIn("passSound.RollOffMaxDistance = PASS_SOUND.rollOff", s)
        self.assertIn("playPassSound(door.rift, isRiding(player))", s)
        play = s[s.index("local function playPassSound(rift, riding)"):s.index("local lastTry = {}")]
        self.assertNotIn("Parent = player", play)
        self.assertNotIn("PlayerGui", play)
        self.assertTrue((CAP59 / "travel-hearing.log").is_file())


if __name__ == "__main__":
    unittest.main()
