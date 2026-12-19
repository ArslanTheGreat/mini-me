"""Map pass 24 round 6: GemGrowth.progress indexes Config.outfitters.steps without a table check, so a missing or bad steps config errors the Gemkin screen."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass24Round6(unittest.TestCase):
    def test_progress_steps_config_guard(self) -> None:
        s = G.read_text(encoding="utf-8")
        block = s[s.index("function Growth.progress(p,id)"):s.index("-- what the next step costs")]
        self.assertIn('local steps = if type(C) == "table" and type(C.steps) == "table" then C.steps else {}', block)
        self.assertIn('return level, copiesOf(p,id), steps[level+1]', block)
        self.assertNotIn('C.steps[level+1]', block)
