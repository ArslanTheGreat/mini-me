"""Map audit pass 61 round 15: PickaxeCarry teleport keeps stow and clears old state (TEST ONLY)."""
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


class MapPass61Round15(unittest.TestCase):
    def test_fix(self):
        s = PC_MAP.read_text(encoding="utf-8")
        self.assertIn("local stowedBefore", s)
        self.assertIn("keptTierKey", s)
        self.assertIn("st.weight = 1", s)
        self.assertIn("st.tierKey = keptTierKey", s)
        self.assertIn("player.CharacterRemoving:Connect(function()\n\tPickaxeCarry.reset()", s)
        self.assertIn("player.CharacterAdded:Connect(function()\n\tPickaxeCarry.reset()", s)
        self.assertEqual(PC_MAP.read_text(encoding="utf-8"), PC_BETA.read_text(encoding="utf-8"))
        self.assertIn("CARRY NOT STALE: 1", (CAP61 / "tool-carry-travel-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
