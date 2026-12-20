"""Map audit pass 64 round 08 (TEST ONLY)."""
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


class MapPass64Round08(unittest.TestCase):
    def test_fix(self):
        s = proof(FAILPROOF)
        for needle in ("PASS64 FAILED DESTINATION PROOF OK", "FAIL_OPTIONS_NIL=1", "FAIL_STATE=refused", "FAIL_NOTE_IS_PLAIN: 1", "FAIL_NOTE=This route is not open yet."):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
