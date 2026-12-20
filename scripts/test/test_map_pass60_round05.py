"""Map audit pass 60 round 05: TravelDoors disabled door stays silent (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round05(unittest.TestCase):
    def test_fix(self):
        s = TD.read_text(encoding="utf-8")
        travel = s[s.index("local function travel(player: Player, door)"):s.index("-- ---------------------------------------------------------------- the portal loop")]
        self.assertRegex(travel, r"if prompt and not prompt\.Enabled then\s+return\s+end")
        self.assertIn("if typeof(player) ~= \"Instance\" or not player:IsA(\"Player\") then", s)
        self.assertIn("DISABLED DOOR SILENT: 1", (CAP60 / "traveldoors-headless-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
