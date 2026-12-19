"""Map pass 20 round 15: TravelDoors placeOnArrival trusts non-finite arrival vectors."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
class MapPass20Round15(unittest.TestCase):
    def test_arrival_vectors_are_finite(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("local function finiteVector(v)", s)
            place = s[s.index("local function placeOnArrival"):s.index("local function watchArrival")]
            self.assertIn("if not finiteVector(p) or not finiteVector(layout.lookAt) then", place)
            self.assertIn("return false", place)
