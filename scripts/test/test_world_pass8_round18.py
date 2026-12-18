"""World pass 8 round 18: TravelDoors.joinSource must reject NaN and infinite tele.from and SourcePlaceId."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"


class T(unittest.TestCase):
    def test_join_source_sanitizes_both_sources(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            join = s[s.index("local function joinSource(player: Player)"):s.index("local function placeOnArrival(")]
            guard = "if from ~= from or from == math.huge or from == -math.huge then"
            tele = "from = safeTonumber(tele.from, 0)"
            source = "from = safeTonumber(data.SourcePlaceId, 0)"
            self.assertIn(tele, join, str(p))
            self.assertIn(source, join, str(p))
            self.assertIn(guard, join, str(p))
            self.assertGreaterEqual(join.count(guard), 2, str(p))
            self.assertLess(join.index(tele), join.index(guard), str(p))
            self.assertLess(join.index(guard), join.index("from = 0", join.index(guard)), str(p))
            self.assertLess(join.index(source), join.rindex(guard), str(p))
            self.assertIn("from = 0", join[join.rindex(guard):], str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
