"""Map audit pass 63 round 10: TravelDoors refusal clears busy, cooldown, pending and travel state (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round10(unittest.TestCase):
    def test_fix(self):
        for p in (TD_MAP, TD_BETA):
            src = p.read_text(encoding="utf-8")
            finish = src[src.index("local function finish(player: Player, door, reason: string"):src.index("local attempt")]
            for needle in ("busy[player] = nil", "tries[player] = nil", "pendingPass[player] = nil", "lastTry[player] = nil", 'player:SetAttribute("BETA_TravelState", "refused")'):
                self.assertIn(needle, finish, str(p))
        self.assertEqual(TD_MAP.read_text(encoding="utf-8"), TD_BETA.read_text(encoding="utf-8"))
        self.assertIn("OTHER_DOOR_WORKS: 1", (CAP / "two-door-refusal-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
