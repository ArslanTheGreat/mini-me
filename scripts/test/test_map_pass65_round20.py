"""Map audit pass 65 round 20 (TEST ONLY)."""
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


class MapPass65Round20(unittest.TestCase):
    def test_fix(self):
        r = proof()
        for needle in ("PASS65 REAL PROOF OK", "PASS65 WAIT LINE PROOF OK", "PASS65 ARRIVAL HOLD PROOF OK", "PASS65 FAILED LINE PROOF OK", "WAIT_LINE_SOURCE=OK", "CLIENT_NOTE_LISTENER=OK"):
            self.assertIn(needle, r)
        self.assertEqual(src(MAP), src(BETA), "BETA/map copies differ")
        self.assertEqual(src(CLIENT), src(BCLIENT), "BETA/map client copies differ")


if __name__ == "__main__":
    unittest.main()
