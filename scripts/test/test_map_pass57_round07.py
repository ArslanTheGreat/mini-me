"""Map audit pass 57 round 07:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round07(unittest.TestCase):
    def test_fix(self):
        for p in TD:
            s = p.read_text(encoding="utf-8")
            travel = s[s.index("local function travel(player: Player, door)"):s.index("-- ---------------------------------------------------------------- the portal loop")]
            self.assertIn("playPassSound(door.rift, isRiding(player))", travel, str(p))
            self.assertIn("door.rift = rift", s, str(p))
            self.assertLess(travel.index("if not ok or not saved then"), travel.index("playPassSound(door.rift, isRiding(player))"), str(p))
            self.assertLess(travel.index("playPassSound(door.rift, isRiding(player))"), travel.index("attempt(player, door, 1, nil)"), str(p))
            self.assertLess(travel.index("if busy[player] then"), travel.index("playPassSound(door.rift, isRiding(player))"), str(p))


if __name__ == "__main__":
    unittest.main()
