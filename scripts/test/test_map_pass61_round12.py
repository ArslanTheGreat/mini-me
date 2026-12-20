"""Map audit pass 61 round 12: Pending pass sound is per player and cleared (TEST ONLY)."""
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


class MapPass61Round12(unittest.TestCase):
    def test_fix(self):
        for p in (TD_MAP, TD_BETA):
            src = p.read_text(encoding="utf-8")
            finish = src[src.index("local function finish(player: Player"):src.index("local attempt")]
            removing = src[src.index("Players.PlayerRemoving:Connect(function(player)"):src.index("if layout.arrival then")]
            self.assertIn("pendingPass[player] = nil", finish, str(p))
            self.assertIn("pendingPass[player] = nil", removing, str(p))
        self.assertIn("sound per real pass: 2", (CAP61 / "two-players-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
