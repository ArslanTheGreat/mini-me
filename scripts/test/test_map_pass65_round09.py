"""Map audit pass 65 round 09 (TEST ONLY)."""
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


class MapPass65Round09(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            fin = s[s.index("local function finish("):s.index("local attempt")]
            self.assertIn("say(player, Cfg.message)", fin, str(p))
            self.assertIn("lastTry[player] = nil\n\tplayer:SetAttribute(\"BETA_TravelState\", \"refused\")", fin, str(p))
        self.assertIn("FAILED_LINE_ONCE_PER_PASS=1", proof(FAILPROOF))


if __name__ == "__main__":
    unittest.main()
