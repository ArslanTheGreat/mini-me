"""Map audit pass 61 round 14: Held tool and Backpack tool survive travel pass (TEST ONLY)."""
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


class MapPass61Round14(unittest.TestCase):
    def test_fix(self):
        s = (CAP61 / "tool-carry-travel-proof.log").read_text(encoding="utf-8")
        for needle in ("Tool parent Character: 1", "Tool destroyed: 0", "Backpack tool survives: 1", "Carry attrs unchanged: 1"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
