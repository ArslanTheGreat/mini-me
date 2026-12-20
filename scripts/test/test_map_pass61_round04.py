"""Map audit pass 61 round 04: Cooldown blocks double travel before 8 seconds (TEST ONLY)."""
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


class MapPass61Round04(unittest.TestCase):
    def test_fix(self):
        s = (CAP61 / "traveldoors-other-doors-proof.log").read_text(encoding="utf-8")
        self.assertEqual(s.count("NO DOUBLE TRAVEL: 1"), 2)
        self.assertEqual(s.count("COOLDOWN 7.9 BLOCKED: 1"), 2)
        for p in (TD_MAP, TD_BETA):
            src = p.read_text(encoding="utf-8")
            self.assertIn("if lastTry[player] and now - lastTry[player] < Cfg.cooldown then", src, str(p))


if __name__ == "__main__":
    unittest.main()
