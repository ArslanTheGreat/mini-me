"""Map pass 25 round 20: TravelDoors.Doors.start indexes raw Cfg.byPlace and reads layout.doors without table checks, so a bad door config errors the map door build."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
class MapPass25Round20(unittest.TestCase):
    def test_start_layout_config_guard(self) -> None:
        for rel in ("projects/hidden-gems/Server/TravelDoors.luau", "projects/hidden-gems-beta/src/server/TravelDoors.luau"):
            s = (ROOT / rel).read_text(encoding="utf-8")
            block = s[s.index("function Doors.start()"):s.index("	local holder = workspace:FindFirstChild(Cfg.folder)")]
            self.assertIn('local byPlace = if type(Cfg.byPlace) == "table" then Cfg.byPlace else {}', block, rel)
            self.assertIn('local layout = byPlace[game.PlaceId]', block, rel)
            self.assertIn('if type(layout) ~= "table" then', block, rel)
            self.assertIn('if not layout then', block, rel)
            self.assertIn('if type(layout.doors) ~= "table" then', block, rel)
            self.assertNotIn('Cfg.byPlace[game.PlaceId]', block, rel)
