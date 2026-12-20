"""Map audit pass 61 round 11: TravelDoors cooldown state is per player (TEST ONLY)."""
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


class MapPass61Round11(unittest.TestCase):
    def test_fix(self):
        s = TD_MAP.read_text(encoding="utf-8")
        for needle in ("local lastTry = {}", "local busy = {}", "local tokens = {}", "lastTry[player]", "busy[player]", "tokens[player]"):
            self.assertIn(needle, s)
        self.assertIn("TWO PLAYERS SAME SECOND OK: 1", (CAP61 / "two-players-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
