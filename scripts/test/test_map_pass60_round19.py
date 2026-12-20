"""Map audit pass 60 round 19: Player leaves wildlife stop disconnects PlayerRemoving (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round19(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        stop = s[s.index("function Wildlife.stop()"):]
        self.assertIn("removingConnection", stop)
        self.assertIn("Disconnect()", stop)
        self.assertIn("removingConnection = nil", stop)


if __name__ == "__main__":
    unittest.main()
