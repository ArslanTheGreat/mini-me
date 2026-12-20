"""Map audit pass 61 round 19: List cues that would warn today as data report only (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
PC_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"
PC_BETA = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
TO_MAP = ROOT / "projects/hidden-gems/Server/ToolOwn.luau"
TO_BETA = ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau"
SA = ROOT / "projects/hidden-gems/src/shared/SoundAssets.luau"
WD = ROOT / "projects/hidden-gems/src/shared/Wildlife.luau"
CAP61 = ROOT / "captures/map-audit-pass61"


class MapPass61Round19(unittest.TestCase):
    def test_fix(self):
        s = (CAP61 / "wildlife-data-report.log").read_text(encoding="utf-8")
        self.assertIn("CUES THAT WOULD WARN TODAY: none", s)
        self.assertIn("warnCues=0", s)
        self.assertEqual(s.count("WOULD WARN: "), 6)


if __name__ == "__main__":
    unittest.main()
