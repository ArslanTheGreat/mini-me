"""Map audit pass 64 round 17 (TEST ONLY)."""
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


class MapPass64Round17(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            travel = s[s.index("local function travel("):s.index("-- ---------------------------------------------------------------- the portal loop")]
            hold = travel[travel.index("if arrivalHold[player] then"):travel.index("if lastTry[player] and now - lastTry[player] < Cfg.cooldown then")]
            self.assertIn("if now < arrivalHold[player] then", hold, str(p))
            self.assertIn("arrivalHold[player] = nil", hold, str(p))
            self.assertIn("lastTry[player] = nil", hold, str(p))
            self.assertIn("if lastTry[player] and now - lastTry[player] < Cfg.cooldown then", travel, str(p))
            reset = s[s.index("local function resetTravel("):s.index("local function watchRespawn(")]
            self.assertIn("arrivalHold[player] = nil", reset, str(p))
            removing = s[s.index("Players.PlayerRemoving:Connect(function(player)"):s.index("if layout.arrival then")]
            self.assertIn("arrivalHold[player] = nil", removing, str(p))


if __name__ == "__main__":
    unittest.main()
