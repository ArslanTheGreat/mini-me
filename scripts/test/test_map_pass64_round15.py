"""Map audit pass 64 round 15 (TEST ONLY)."""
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


class MapPass64Round15(unittest.TestCase):
    def test_fix(self):
        for p in (MAP, BETA):
            s = src(p)
            self.assertIn("arrivalHold = 1.5", s, str(p))
            self.assertIn("local ARRIVAL_SOUND = {", s, str(p))
            self.assertIn("local function playArrivalCue(player: Player, root: any): boolean", s, str(p))
            self.assertIn('sound.Name = "TravelArrivalCue"', s, str(p))
            self.assertIn("sound.PlayOnRemove = false", s, str(p))
            self.assertIn("sound:Play()", s, str(p))


if __name__ == "__main__":
    unittest.main()
