"""Map audit pass 65 round 07 (TEST ONLY)."""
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


class MapPass65Round07(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            self.assertIn("local waitRun = {}", s, str(p))
            self.assertIn("local function cancelWait(player: Player)", s, str(p))
            reset = s[s.index("local function resetTravel("):s.index("local function watchRespawn(")]
            self.assertIn("cancelWait(player)", reset, str(p))
            finish = s[s.index("local function finish("):s.index("local attempt")]
            self.assertIn("cancelWait(player)", finish, str(p))
            removing = s[s.index("Players.PlayerRemoving:Connect(function(player)"):s.index("if layout.arrival then")]
            self.assertIn("cancelWait(player)", removing, str(p))


if __name__ == "__main__":
    unittest.main()
