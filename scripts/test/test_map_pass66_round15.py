"""Map audit pass 66 round 15 (TEST ONLY)."""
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

class MapPass66Round15(unittest.TestCase):
    def test_fix(self):
        c = src(CLIENT)
        for bad in ("Cooldown", "Countdown", "WaitUntil"):
            self.assertNotIn(bad, c)
        self.assertNotIn('promptGui.Name = "HG_TravelWait"', c)
        self.assertIn('gui.Name = "HG_TravelLine"', c)
        for p in (MAP, BETA):
            s = src(p)
            fn = s[s.index("local function waitCountdown("):]
            fn = fn[:fn.index("\nend\n", fn.index("task.delay(1, tick)")) + 5]
            self.assertIn("local left = Cfg.cooldown - (os.clock() - started)", fn, str(p))
            self.assertIn("if left <= 0 then", fn, str(p))
            self.assertNotIn("Wait 0", fn, str(p))
        self.assertIn("PASS65 WAIT LINE PROOF OK", proof(ROOT / "captures/map-audit-pass65/wait-line-proof.log"))
        self.assertIn("PASS66 REAL PROOF OK", proof())

if __name__ == "__main__":
    unittest.main()
