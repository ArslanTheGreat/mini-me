"""Map audit pass 60 round 18: Player leaves cleanup removes active and folder (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round18(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        leave = s[s.index("function router:Leave(player)"):s.index("function router:Sync(")]
        self.assertIn("sound:Stop()", leave)
        self.assertIn("sound:Destroy()", leave)
        self.assertIn("self.active[player] = nil", leave)
        self.assertIn("WILDLIFE_AUDIO_FOLDER", leave)
        self.assertIn("child:Destroy()", leave)


if __name__ == "__main__":
    unittest.main()
