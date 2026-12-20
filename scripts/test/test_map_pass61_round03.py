"""Map audit pass 61 round 03: Lost Meridian real layout and cooldown 8 (TEST ONLY)."""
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


class MapPass61Round03(unittest.TestCase):
    def test_fix(self):
        s = (CAP61 / "traveldoors-other-doors-proof.log").read_text(encoding="utf-8")
        block = s[s.index("PLACE LostMeridian"):]
        self.assertIn("place=86033568702773", block)
        self.assertIn("doors=2", block)
        self.assertIn("cooldown=8", block)
        self.assertIn("PROMPT BLOCKED ON COOLDOWN: 1", block)


if __name__ == "__main__":
    unittest.main()
