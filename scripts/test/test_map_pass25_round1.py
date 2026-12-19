"""Map pass 25 round 1: Guide.state loops raw Guidebook.floorOrder, so a missing or non-table page order errors the guidebook screen."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDE = ROOT / 'projects/hidden-gems/Server/Guide.luau'
class MapPass25Round1(unittest.TestCase):
    def test_state_floor_order_config_guard(self) -> None:
        s = GUIDE.read_text(encoding="utf-8")
        block = s[s.index("function Guide.state(player)"):s.index("local function pageFloor(value)")]
        self.assertIn('local order = if type(Guidebook.floorOrder) == "table" then Guidebook.floorOrder else {}', block)
        self.assertIn('for _, floor in ipairs(order) do', block)
        self.assertNotIn('for _, floor in ipairs(Guidebook.floorOrder) do', block)
