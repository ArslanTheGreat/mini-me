"""Map audit pass 64 round 10 (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
CLIENT = ROOT / "projects/hidden-gems/Client/TravelDoorsClient.luau"
BCLIENT = ROOT / "projects/hidden-gems-beta/src/client/TravelDoorsClient.luau"
PROOF = ROOT / "captures/map-audit-pass64/real-proof.log"
FAILPROOF = ROOT / "captures/map-audit-pass64/failed-destination-proof.log"
ARRPROOF = ROOT / "captures/map-audit-pass64/arrival-proof.log"
DOC = ROOT / "docs/MAP-AUDIT-PASS64.md"


def src(p=MAP):
    return p.read_text(encoding="utf-8")


def proof(p=PROOF):
    return p.read_text(encoding="utf-8")


class MapPass64Round10(unittest.TestCase):
    def test_fix(self):
        s = src()
        handler = s[s.index("TeleportService.TeleportInitFailed:Connect"):s.index("Players.PlayerRemoving:Connect")]
        self.assertNotIn("WalkSpeed", handler)
        self.assertNotIn("JumpPower", handler)
        self.assertNotIn("JumpHeight", handler)
        self.assertNotIn("ContextActionService", handler)
        for needle in ("NO_FROZEN_INPUT=1", "NEXT_DOOR_WORKS=1"):
            self.assertIn(needle, proof(FAILPROOF))


if __name__ == "__main__":
    unittest.main()
