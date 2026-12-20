"""Map audit pass 64 round 19 (TEST ONLY)."""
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


class MapPass64Round19(unittest.TestCase):
    def test_fix(self):
        s = proof(ARRPROOF)
        for needle in ("PASS64 ARRIVAL PROOF OK", "ARRIVAL_CUE_ONCE=1", "ARRIVAL_CUE_PLAYS=1", "ARRIVAL_HOLD_BLOCKS=1", "ARRIVAL_HOLD_SECONDS=1.5", "ARRIVAL_ACCEPT_AT_HOLD=1"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
