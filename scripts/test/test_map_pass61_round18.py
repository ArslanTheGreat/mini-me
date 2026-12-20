"""Map audit pass 61 round 18: All 19 creature rows have real SoundAsset ids (TEST ONLY)."""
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


class MapPass61Round18(unittest.TestCase):
    def test_fix(self):
        s = (CAP61 / "wildlife-data-report.log").read_text(encoding="utf-8")
        rows = [l for l in s.splitlines() if l.startswith("CREATURE ")]
        self.assertEqual(len(rows), 19)
        for species, count in (("meadow_hopper", 4), ("pine_stag", 2), ("lake_glimmer", 5), ("reef_ray", 3), ("sky_ray", 3), ("emberling", 2)):
            self.assertEqual(sum(1 for r in rows if f"species={species} " in r), count, species)
        for r in rows:
            self.assertRegex(r, r"id=rbxasset://sounds/[^\s]+")


if __name__ == "__main__":
    unittest.main()
