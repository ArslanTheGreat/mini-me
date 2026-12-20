"""Map audit pass 65 round 03 (TEST ONLY)."""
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


class MapPass65Round03(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            travel = s[s.index("local function travel("):s.index("-- ---------------------------------------------------------------- the portal loop")]
            branch = travel[travel.index("if lastTry[player] and now - lastTry[player] < Cfg.cooldown then"):]
            branch = branch[:branch.index("\treturn\n\tend") + len("\treturn\n\tend")]
            self.assertIn("if not waitRun[player] then", branch, str(p))
            self.assertIn("waitCountdown(player, lastTry[player])", branch, str(p))
            fn = s[s.index("local function waitCountdown("):s.index("local function optionsFor") if s.index("local function waitCountdown(") < s.index("local function optionsFor") else s.index("local function finish(")]
            self.assertIn("task.delay(1, tick)", fn, str(p))


if __name__ == "__main__":
    unittest.main()
