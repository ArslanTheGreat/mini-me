"""Map audit pass 66 round 10 (TEST ONLY)."""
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

class MapPass66Round10(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            travel = s[s.index("local function travel("):s.index("-- ---------------------------------------------------------------- the portal loop")]
            self.assertIn("if waitRun[player] and waitDoor[player] ~= door then", travel, str(p))
            self.assertIn("waitDoor[player] = door", travel, str(p))
            self.assertIn('player:SetAttribute("BETA_TravelNoteDoor", door.key)', travel, str(p))
            self.assertIn("waitCountdown(player, lastTry[player])", travel, str(p))
        self.assertIn("TWO_DOOR_OLD_TASK_STOPPED=1", proof(TWODOOR))

if __name__ == "__main__":
    unittest.main()
