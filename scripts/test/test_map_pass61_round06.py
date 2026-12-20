"""Map audit pass 61 round 06: Other doors walk and ride cues both places (TEST ONLY)."""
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


class MapPass61Round06(unittest.TestCase):
    def test_fix(self):
        s = (CAP61 / "traveldoors-other-doors-proof.log").read_text(encoding="utf-8")
        self.assertEqual(s.count("WALK CUE OK"), 2)
        self.assertEqual(s.count("RIDE CUE OK"), 2)
        self.assertIn("rbxasset://sounds/electronicpingshort.wav", s)
        self.assertIn("rbxasset://sounds/swordslash.wav", s)
        self.assertIn("speed=1.15", s)


if __name__ == "__main__":
    unittest.main()
