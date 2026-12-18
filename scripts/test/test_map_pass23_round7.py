"""Map pass 23 round 7: GemkinMine.rareChance computes base and swing.luck raw, so a non-table swing or string base errors the rare roll."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
MINE = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass23Round7(unittest.TestCase):
    def test_rare_chance_type_guards(self) -> None:
        s = MINE.read_text(encoding="utf-8")
        self.assertIn('local b = if type(base) == "number" and base == base and base ~= math.huge and base ~= -math.huge then base else 0', s)
        self.assertIn('local luck = if type(swing) == "table" and type(swing.luck) == "number"', s)
        self.assertIn('return math.clamp(b * (1 + luck), 0, 1)', s)
