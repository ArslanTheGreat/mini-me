"""Map pass 21 round 13: TravelDoors start print calls tonumber on a non-number ClearHeight attribute."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
class MapPass21Round13(unittest.TestCase):
    def test_clear_height_print_safe(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn('safeTonumber(model:GetAttribute("ClearHeight"), 0)', s)
            self.assertNotIn('tonumber(model:GetAttribute("ClearHeight"))', s)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))
