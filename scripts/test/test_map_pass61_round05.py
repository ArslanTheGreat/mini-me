"""Map audit pass 61 round 05: Sound only on a real accepted pass (TEST ONLY)."""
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


class MapPass61Round05(unittest.TestCase):
    def test_fix(self):
        s = (CAP61 / "traveldoors-other-doors-proof.log").read_text(encoding="utf-8")
        for needle in ("REFUSED PASS NO SOUND: 1", "RETRY ACCEPTED SOUND ONCE: 1", "SOUND ONLY ON REAL PASS: 1"):
            self.assertIn(needle, s)
        for p in (TD_MAP, TD_BETA):
            src = p.read_text(encoding="utf-8")
            self.assertIn("if deferPassSound then return true end", src, str(p))
            self.assertIn("pendingPass[player] = { rift = door.rift, riding = isRiding(player) }", src, str(p))
            attempt = src[src.index("function attempt(player: Player, door, count: number"):src.index("local function travel(player: Player, door)")]
            self.assertIn("playPassSound(pending.rift, pending.riding)", attempt, str(p))


if __name__ == "__main__":
    unittest.main()
