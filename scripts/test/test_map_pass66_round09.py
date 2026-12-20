"""Map audit pass 66 round 09 (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
CLIENT = ROOT / "projects/hidden-gems/Client/TravelDoorsClient.luau"
BCLIENT = ROOT / "projects/hidden-gems-beta/src/client/TravelDoorsClient.luau"
REAL = ROOT / "captures/map-audit-pass66/real-proof.log"
PHONE = ROOT / "captures/map-audit-pass66/phone-fit-proof.log"
CARD = ROOT / "captures/map-audit-pass66/card-page-proof.log"
LEAVE = ROOT / "captures/map-audit-pass66/leave-zone-proof.log"
TWODOOR = ROOT / "captures/map-audit-pass66/two-door-proof.log"
DOC = ROOT / "docs/MAP-AUDIT-PASS66.md"

def src(p=MAP):
    return p.read_text(encoding="utf-8")

def proof(p=REAL):
    return p.read_text(encoding="utf-8")

class MapPass66Round09(unittest.TestCase):
    def test_fix(self):
        s = proof(LEAVE)
        for needle in ("LEAVE_DOOR_ZONE_CANCEL=1", "LEAVE_TELEPORT_CANCEL=1", "LEAVE_PROMPT_HIDDEN_CLEAR=1", "PASS66 LEAVE PROOF OK"):
            self.assertIn(needle, s)

if __name__ == "__main__":
    unittest.main()
