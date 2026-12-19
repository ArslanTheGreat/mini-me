"""Map pass 23 round 5: GemkinMine.levelMultiplier compares raw level to number anchors, so a string level errors every stat line."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
MINE = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass23Round5(unittest.TestCase):
    def test_level_multiplier_input_guard(self) -> None:
        s = MINE.read_text(encoding="utf-8")
        self.assertIn('function GemkinMine.levelMultiplier(level)\n\tif type(level) ~= "number" or level ~= level or level == math.huge or level == -math.huge then\n\t\treturn anchors[1].mult\n\tend', s)
