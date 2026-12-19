"""Map pass 24 round 16: HG_Warp.onTriggered passes any non-nil route value to TeleportAsync, so a string or NaN target reaches the teleport call."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
W = ROOT / 'projects/hidden-gems/Server/Top/HG_Warp.luau'
class MapPass24Round16(unittest.TestCase):
    def test_on_triggered_place_id_number_guard(self) -> None:
        s = W.read_text(encoding="utf-8")
        block = s[s.index("local function onTriggered(pad, player)"):s.index("local function setupPad(pad)")]
        self.assertIn('if placeId == nil then\n\t\ttell(player, "This route is not open yet.")\n\t\treturn\n\tend\n\tif type(placeId) ~= "number" or placeId ~= placeId or placeId == math.huge or placeId == -math.huge then', block)
        self.assertIn('if type(placeId) ~= "number"', s)
