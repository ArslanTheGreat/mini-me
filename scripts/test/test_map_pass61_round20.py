"""Map audit pass 61 round 20: Real Wildlife cue data keeps real ids and pass 60 proof (TEST ONLY)."""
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


class MapPass61Round20(unittest.TestCase):
    def test_fix(self):
        sa = SA.read_text(encoding="utf-8")
        for cue in ("CreatureChirp", "CreatureLow", "WaterLap", "ReefPulse", "Wingbeat"):
            m = re.search(r"\b" + cue + r" = \{ id = \"([^\"]+)\"", sa)
            self.assertTrue(m and m.group(1).startswith("rbxasset://sounds/"), cue)
        log = (ROOT / "captures/map-audit-pass60/wildlife-audio-proof.log").read_text(encoding="utf-8")
        self.assertIn("PASS60 WILDLIFE AUDIO PROOF OK", log)
        self.assertEqual(sum(1 for l in (CAP61 / "wildlife-data-report.log").read_text(encoding="utf-8").splitlines() if l.startswith("CREATURE ")), 19)


if __name__ == "__main__":
    unittest.main()
