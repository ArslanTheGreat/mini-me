"""Map pass 21 round 11: TravelDoors.joinSource calls tonumber on non-number teleport source values."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
class MapPass21Round11(unittest.TestCase):
    def test_source_values_type_checked(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("local function safeTonumber(value, fallback: number): number", s)
            join = s[s.index("local function joinSource(player: Player)"):s.index("local function placeOnArrival(")]
            self.assertIn("from = safeTonumber(tele.from, 0)", join)
            self.assertIn("from = safeTonumber(data.SourcePlaceId, 0)", join)
            self.assertEqual(join.count("from = sourceId(from)"), 2)
            self.assertNotIn("tonumber(tele.from)", join)
            self.assertNotIn("tonumber(data.SourcePlaceId)", join)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))
