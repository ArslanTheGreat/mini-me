"""Map pass 22 round 11: GemkinMine.levelOf has no defaults for stale Config Gemkin levels."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
MINE = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass22Round11(unittest.TestCase):
    def test_level_of_config_defaults(self) -> None:
        s = MINE.read_text(encoding="utf-8")
        self.assertIn('local minLevel = if type(G.minLevel) == "number" and G.minLevel == G.minLevel then G.minLevel else 1', s)
        self.assertIn('local maxLevel = if type(G.maxLevel) == "number" and G.maxLevel == G.maxLevel then G.maxLevel else 100', s)
        self.assertIn('local level = minLevel + (maxLevel - minLevel) * (math.clamp(step, 0, top) / top)', s)
