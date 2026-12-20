"""Map audit pass 64 round 01 (TEST ONLY)."""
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


class MapPass64Round01(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            for needle in ('name = "WELLMOUTH"', 'name = "HOLLOW LANTERNS"', 'name = "LOST MERIDIAN"'):
                self.assertIn(needle, s, str(p))
        self.assertEqual(src(MAP), src(BETA), "BETA/map copies differ")
        self.assertIn("PROMPT_NAMES_WELLMOUTH=OK", proof())


if __name__ == "__main__":
    unittest.main()
