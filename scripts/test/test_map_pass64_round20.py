"""Map audit pass 64 round 20 (TEST ONLY)."""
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


class MapPass64Round20(unittest.TestCase):
    def test_fix(self):
        s = proof(ARRPROOF)
        for needle in ("RESPAWN_CUE_STILL=1", "ARRIVAL_CUE_PLAYS=1", "ARRIVAL_HOLD_BLOCKS=1"):
            self.assertIn(needle, s)
        r = proof()
        for needle in ("PASS64 REAL PROOF OK", "PROMPT_NAMES_WELLMOUTH=OK", "PASS64 FAILED DESTINATION PROOF OK", "PASS64 ARRIVAL PROOF OK", "UX_GAP_REPORTED=1"):
            self.assertIn(needle, r)


if __name__ == "__main__":
    unittest.main()
