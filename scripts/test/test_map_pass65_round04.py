"""Map audit pass 65 round 04 (TEST ONLY)."""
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


class MapPass65Round04(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            fn = s[s.index("local function waitCountdown("):]
            fn = fn[:fn.index("\nend\n", fn.index("task.delay(1, tick)")) + 5]
            self.assertIn("local left = Cfg.cooldown - (os.clock() - started)", fn, str(p))
            self.assertIn("if left <= 0 then", fn, str(p))
            self.assertIn('player:SetAttribute("BETA_TravelNote", "")', fn, str(p))
            self.assertIn("if n ~= lastN then", fn, str(p))
            self.assertNotIn("Wait 0", fn, str(p))
        self.assertIn("WAIT_COUNTDOWN_TICKS=7", proof(WAITPROOF))


if __name__ == "__main__":
    unittest.main()
