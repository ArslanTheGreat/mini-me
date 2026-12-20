"""Map audit pass 66 round 01 (TEST ONLY)."""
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

class MapPass66Round01(unittest.TestCase):
    def test_fix(self):
        for p in (CLIENT, BCLIENT):
            c = src(p)
            show = c[c.index("local function showLine(text: string)"):c.index("local function clearLine()")]
            self.assertIn("local hidden = cardPageOpen()", show, str(p))
            self.assertIn("label.TextWrapped = false", show, str(p))
            self.assertIn("label.TextScaled = true", show, str(p))
            self.assertIn("label.TextTruncate = Enum.TextTruncate.None", show, str(p))
        for needle in ("PHONE_FIT_SOURCE=OK", "PHONE_280_FIT=1"):
            self.assertIn(needle, proof(PHONE))

if __name__ == "__main__":
    unittest.main()
