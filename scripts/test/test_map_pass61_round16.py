"""Map audit pass 61 round 16: ToolOwn never loses a tool on travel (TEST ONLY)."""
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


class MapPass61Round16(unittest.TestCase):
    def test_fix(self):
        s = TO_MAP.read_text(encoding="utf-8")
        self.assertIn("It never deletes a tool", s)
        self.assertIn('DEFAULT_TOOLS = "sack,lantern,spyglass,shield,bandage"', s)
        self.assertIn("retiredFolder()", s)
        self.assertEqual(TO_MAP.read_text(encoding="utf-8"), TO_BETA.read_text(encoding="utf-8"))
        td = TD_MAP.read_text(encoding="utf-8")
        travel = td[td.index("local function travel(player: Player, door)"):td.index("-- ---------------------------------------------------------------- the portal loop")]
        self.assertIn("return Save.save(player)", travel)
        self.assertLess(travel.index("return Save.save(player)"), travel.index("attempt(player, door, 1, nil)"))
        attempt = td[td.index("function attempt(player: Player, door, count: number"):td.index("local function travel(player: Player, door)")]
        self.assertIn("TeleportService:TeleportAsync(Places[door.key]", attempt)
        self.assertIn("TOOL SURVIVES TRAVEL: 1", (CAP61 / "tool-carry-travel-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
