"""Map audit pass 65 round 01 (TEST ONLY)."""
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


class MapPass65Round01(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            travel = s[s.index("local function travel("):s.index("-- ---------------------------------------------------------------- the portal loop")]
            branch = travel[travel.index("if lastTry[player] and now - lastTry[player] < Cfg.cooldown then"):]
            branch = branch[:branch.index("\treturn\n\tend") + len("\treturn\n\tend")]
            self.assertIn("Wait %d more seconds...", branch, str(p))
            self.assertIn("say(player, string.format(\"Wait %d more seconds...\", n))", branch, str(p))
        for needle in ("WAIT_LINE_SOURCE=OK", "WAIT_TEXT=Wait 8 more seconds..."):
            self.assertIn(needle, proof())


if __name__ == "__main__":
    unittest.main()
