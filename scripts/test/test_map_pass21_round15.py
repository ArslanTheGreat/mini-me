"""Map pass 21 round 15: cave light heartbeat adds a non-finite dt into accrued and freezes the fade."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ZONE = (ROOT / "projects/hidden-gems-beta/src/server/ZoneLight.luau", ROOT / "projects/hidden-gems/Server/ZoneLight.luau")
UNDER = (ROOT / "projects/hidden-gems-beta/src/client/UndergroundLight.luau", ROOT / "projects/hidden-gems/Client/UndergroundLight.luau")
GUARD = 'if type(dt) ~= "number" or dt ~= dt or dt == math.huge or dt == -math.huge or dt < 0 then'
class MapPass21Round15(unittest.TestCase):
    def test_zone_light_heartbeat_dt_guard(self) -> None:
        for path in ZONE:
            s = path.read_text(encoding="utf-8")
            block = s[s.index("RunService.Heartbeat:Connect(function(dt)"):]
            self.assertIn(GUARD, block)
            self.assertLess(block.index(GUARD), block.index("accrued += dt"))
    def test_underground_light_heartbeat_dt_guard(self) -> None:
        for path in UNDER:
            s = path.read_text(encoding="utf-8")
            block = s[s.index("RunService.Heartbeat:Connect(function(dt)"):]
            self.assertIn(GUARD, block)
            self.assertLess(block.index(GUARD), block.index("accrued += dt"))
