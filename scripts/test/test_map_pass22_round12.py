"""Map pass 22 round 12: GemkinMine.stats multiplies missing or non-number stat fields, erroring swings."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
MINE = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass22Round12(unittest.TestCase):
    def test_stats_finite_defaults(self) -> None:
        s = MINE.read_text(encoding="utf-8")
        self.assertIn('local function stat(name)', s)
        self.assertIn('Power = stat("Power") * mult', s)
        self.assertIn('Endurance = stat("Endurance") * mult', s)
