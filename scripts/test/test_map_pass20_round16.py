"""Map pass 20 round 16: TravelDoors joinSource trusts a NaN/fractional teleport source id."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
class MapPass20Round16(unittest.TestCase):
    def test_source_id_sanitized(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("local function sourceId(value): number", s)
            join = s[s.index("local function joinSource"):s.index("local function placeOnArrival")]
            self.assertEqual(join.count("from = sourceId(from)"), 2)
            self.assertIn("from = sourceId(from)", join)
