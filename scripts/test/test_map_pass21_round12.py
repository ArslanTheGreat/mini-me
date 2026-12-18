"""Map pass 21 round 12: TravelDoors config cooldown trusts raw Warp.CooldownSeconds."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
class MapPass21Round12(unittest.TestCase):
    def test_config_cooldown_sanitized(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("local function cooldownSeconds(value)", s)
            self.assertIn("cooldown = cooldownSeconds(Warp.CooldownSeconds),", s)
            self.assertNotIn("cooldown = Warp.CooldownSeconds,", s)
            block = s[s.index("local function cooldownSeconds(value)"):s.index("local Cfg = {")]
            self.assertIn('if type(value) ~= "number" and type(value) ~= "string" then', block)
            self.assertIn("n <= 0", block)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))
