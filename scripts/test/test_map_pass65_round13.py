"""Map audit pass 65 round 13 (TEST ONLY)."""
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


class MapPass65Round13(unittest.TestCase):
    def test_fix(self):
        s = proof(ARRPROOF)
        for needle in ("ARRIVAL_HOLD_BLOCKS=1", "ARRIVAL_HOLD_QUEUED=0", "ARRIVAL_HOLD_FIRST_PRESS_TRAVELS=1", "ARRIVAL_HOLD_FIRST_PRESS_CUES=1", "ARRIVAL_ACCEPT_AT_HOLD=1", "ARRIVAL_HOLD_SECONDS=1.5"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
