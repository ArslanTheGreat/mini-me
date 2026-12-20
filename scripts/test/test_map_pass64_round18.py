"""Map audit pass 64 round 18 (TEST ONLY)."""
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


class MapPass64Round18(unittest.TestCase):
    def test_fix(self):
        self.assertEqual(src(MAP), src(BETA), "BETA/map copies differ")
        for p in (MAP, BETA):
            s = src(p)
            self.assertIn("if lastTry[player] and now - lastTry[player] < Cfg.cooldown then", s, str(p))
            self.assertIn("lastTry[player] = os.clock()", s, str(p))
            self.assertIn("if placeOnArrival(player, char, layout) and firstArrival then", s, str(p))
            self.assertIn("local wait = if result == Enum.TeleportResult.Flooded then math.min(Cfg.floodDelay, Cfg.cooldown) else Cfg.retryDelay", s, str(p))


if __name__ == "__main__":
    unittest.main()
