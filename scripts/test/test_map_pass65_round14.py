"""Map audit pass 65 round 14 (TEST ONLY)."""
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


class MapPass65Round14(unittest.TestCase):
    def test_fix(self):
        s = proof(ARRPROOF)
        for needle in ("ARRIVAL_HOLD_MANY_PRESSES_STILL_ZERO=1", "ARRIVAL_HOLD_NO_STUCK=1", "ARRIVAL_HOLD_END_ONE=1"):
            self.assertIn(needle, s)
        self.assertEqual(src(MAP), src(BETA), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
