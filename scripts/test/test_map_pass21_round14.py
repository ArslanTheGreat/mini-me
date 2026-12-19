"""Map pass 21 round 14: HG_Warp.cooldownSeconds calls tonumber on a non-number config value."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
WARP = ROOT / "projects/hidden-gems/Server/Top/HG_Warp.luau"
class MapPass21Round14(unittest.TestCase):
    def test_warp_cooldown_type_checked(self) -> None:
        s = WARP.read_text(encoding="utf-8")
        block = s[s.index("local function cooldownSeconds()"):s.index("local function tell(")]
        self.assertIn("local value = warp and warp.CooldownSeconds", block)
        self.assertIn('local n = if type(value) == "number" or type(value) == "string" then tonumber(value) else nil', block)
        self.assertNotIn("tonumber(warp.CooldownSeconds)", block)
