"""Map pass 24 round 15: HG_Warp.onTriggered indexes Config.Warp.Places without checking it is a table, so a bad warp config errors the pad route check."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
W = ROOT / 'projects/hidden-gems/Server/Top/HG_Warp.luau'
class MapPass24Round15(unittest.TestCase):
    def test_on_triggered_places_table_guard(self) -> None:
        s = W.read_text(encoding="utf-8")
        block = s[s.index("local function onTriggered(pad, player)"):s.index("local function setupPad(pad)")]
        self.assertIn('local rawPlaces = warp and warp.Places', block)
        self.assertIn('local places = if type(rawPlaces) == "table" then rawPlaces else {}', block)
        self.assertIn('local placeId = places[key]', block)
        self.assertNotIn('local places = (warp and warp.Places) or {}', block)
