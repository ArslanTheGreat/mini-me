"""Map audit pass 65 round 08 (TEST ONLY)."""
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


class MapPass65Round08(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            succeed = s[s.index("local function succeed("):s.index("function attempt(")]
            self.assertIn("clearNote(player)", succeed, str(p))
            self.assertIn("local function clearNote(player: Player)", s, str(p))
        self.assertIn("FAILED_LINE_CLEARS_ON_SUCCESS=1", proof(FAILPROOF))


if __name__ == "__main__":
    unittest.main()
