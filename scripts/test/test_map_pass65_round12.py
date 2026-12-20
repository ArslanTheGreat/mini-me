"""Map audit pass 65 round 12 (TEST ONLY)."""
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


class MapPass65Round12(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            travel = s[s.index("local function travel("):s.index("-- ---------------------------------------------------------------- the portal loop")]
            self.assertIn("arrivalHold[player]", travel, str(p))
            self.assertIn("if now < arrivalHold[player] then", travel, str(p))
            self.assertIn("if busy[player] then", travel, str(p))
            self.assertIn("lastTry[player] = now", travel, str(p))
        self.assertIn("ARRIVAL_HOLD_PRESS_NO_QUEUE=1", proof(ARRPROOF))


if __name__ == "__main__":
    unittest.main()
