"""Map pass 21 round 10: map HG_TravelDoors.cooldownSeconds calls tonumber on a non-number config value."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
TD = ROOT / "projects/hidden-gems/Server/Top/HG_TravelDoors.luau"
class MapPass21Round10(unittest.TestCase):
    def test_cooldown_type_guarded(self) -> None:
        s = TD.read_text(encoding="utf-8")
        block = s[s.index("local function cooldownSeconds(value)"):s.index("local Cfg = {")]
        self.assertIn('if type(value) ~= "number" and type(value) ~= "string" then', block)
        self.assertGreater(block.index('if type(value) ~= "number"'), block.index("local function cooldownSeconds(value)"))
        self.assertLess(block.index('if type(value) ~= "number"'), block.index("local n = tonumber(value)"))
