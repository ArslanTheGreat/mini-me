"""Map pass 24 round 10: GemkinMine.channelOf calls string.lower on a non-string ability effect, so a corrupt roster effect errors the ability table build."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
M = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass24Round10(unittest.TestCase):
    def test_channel_of_effect_type_guard(self) -> None:
        s = M.read_text(encoding="utf-8")
        block = s[s.index("local function channelOf(effect)"):s.index("local function conditionOf(effect)")]
        self.assertIn('local text = string.lower(if type(effect) == "string" then effect else "")', block)
        self.assertNotIn('local text = string.lower(effect or "")', block)
