"""Map pass 25 round 19: TravelDoors.placeOnArrival calls char:FindFirstChild and reads layout.arrival without checking char or layout, so a bad arrival errors the map walk-in."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
class MapPass25Round19(unittest.TestCase):
    def test_place_on_arrival_char_layout_guard(self) -> None:
        for rel in ("projects/hidden-gems/Server/TravelDoors.luau", "projects/hidden-gems-beta/src/server/TravelDoors.luau"):
            s = (ROOT / rel).read_text(encoding="utf-8")
            block = s[s.index("local function placeOnArrival(player: Player, char: Model, layout): boolean"):s.index("local function watchArrival(player: Player, layout)")]
            self.assertIn('if typeof(char) ~= "Instance" or type(layout) ~= "table" then\n\t\treturn false\n\tend', block, rel)
            self.assertLess(block.index('typeof(char) ~= "Instance"'), block.index('char:FindFirstChild'), block)
