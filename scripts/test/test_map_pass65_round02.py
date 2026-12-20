"""Map audit pass 65 round 02 (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
CLIENT = ROOT / "projects/hidden-gems/Client/TravelDoorsClient.luau"
BCLIENT = ROOT / "projects/hidden-gems-beta/src/client/TravelDoorsClient.luau"
PROOF = ROOT / "captures/map-audit-pass65/real-proof.log"
WAITPROOF = ROOT / "captures/map-audit-pass65/wait-line-proof.log"
ARRPROOF = ROOT / "captures/map-audit-pass65/arrival-hold-proof.log"
FAILPROOF = ROOT / "captures/map-audit-pass65/failed-line-proof.log"
DOC = ROOT / "docs/MAP-AUDIT-PASS65.md"


def src(p=MAP):
    return p.read_text(encoding="utf-8")


def proof(p=PROOF):
    return p.read_text(encoding="utf-8")


class MapPass65Round02(unittest.TestCase):
    def test_fix(self):
        c = src(CLIENT)
        self.assertIn('player:GetAttributeChangedSignal("BETA_TravelNote"):Connect', c)
        self.assertIn("showLine(note)", c)
        self.assertIn("clearLine()", c)
        self.assertEqual(src(CLIENT), src(BCLIENT), "BETA/map client copies differ")
        self.assertIn("CLIENT_NOTE_LISTENER=OK", proof())


if __name__ == "__main__":
    unittest.main()
