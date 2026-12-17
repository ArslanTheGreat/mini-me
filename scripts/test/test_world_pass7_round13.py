"""World pass 7 round 13: BETA travel must stop when the save before teleport fails."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "HG_TravelDoors.luau"

class T(unittest.TestCase):
    def test_failed_save_refuses_before_attempt(self):
        s = B.read_text(encoding="utf-8")
        body = s[s.index("local function travel(player: Player, door)"):]
        body = body[:body.index("\nend")]
        self.assertIn("local token = nextToken(player)", body)
        self.assertIn("if not ok or not saved then", body)
        self.assertIn('finish(player, door, "could not save the profile before travel", token)', body)
        self.assertLess(body.index("if not ok or not saved then"), body.index("attempt(player, door, 1, nil)"))
        self.assertLess(body.index("Save.save(player)"), body.index("if not ok or not saved then"))
        m = M.read_text(encoding="utf-8")
        self.assertIn("if not ok or not saved then", m)
        self.assertIn('finish(player, trip, "Could not save. Travel paused.")', m)

if __name__ == "__main__":
    unittest.main()
