"""Map audit pass 66 round 07 (TEST ONLY)."""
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

class MapPass66Round07(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            self.assertIn("local waitDoor = {}", s, str(p))
            self.assertIn("local function leftDoorZone(player: Player, door): boolean", s, str(p))
            self.assertIn("if door and leftDoorZone(player, door) then", s, str(p))
            self.assertIn("cancelWait(player)\n\t\t\tclearNote(player)", s, str(p))
            self.assertIn("local waitAt = waitDoor[player]", s, str(p))
        self.assertIn("LEAVE_ZONE_CLEARED=1", proof(LEAVE))

if __name__ == "__main__":
    unittest.main()
