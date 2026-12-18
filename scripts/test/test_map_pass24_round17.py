"""Map pass 24 round 17: Ore.onMap indexes Config.Warp.Places and calls m:GetAttribute without checking the node or config tables, so a bad node errors the ore map check."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass24Round17(unittest.TestCase):
    def test_on_map_node_config_guards(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        block = s[s.index("function Ore.onMap(m)"):s.index("local function tickTeam(player,session,dt)")]
        self.assertIn('if typeof(m) ~= "Instance" then\n\t\treturn false\n\tend', block)
        self.assertIn('local warp = if type(Config) == "table" then Config.Warp else nil', block)
        self.assertIn('local places = if type(warp) == "table" and type(warp.Places) == "table" then warp.Places else {}', block)
        self.assertIn('return type(key) == "string" and places[key] == game.PlaceId', block)
