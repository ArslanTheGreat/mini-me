"""Map audit pass 64 round 02 (TEST ONLY)."""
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


class MapPass64Round02(unittest.TestCase):
    def test_fix(self):
        s = proof()
        for needle in ("PROMPT_NAMES_WELLMOUTH=OK", "WELLMOUTH_PROMPTS=2", "STALE_WRONG_NAME=0", "EMPTY_PROMPT=0", "PROMPT_ACTION_USEFUL=1"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
