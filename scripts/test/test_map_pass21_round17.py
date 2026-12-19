"""Map pass 21 round 17: RushHud.secondsLeft calls tonumber before checking the value type."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/RushHud.luau"
MAP = ROOT / "projects/hidden-gems/Client/RushHud.luau"
class MapPass21Round17(unittest.TestCase):
    def test_type_checked_before_tonumber(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            helper = s[s.index("local function secondsLeft(value)"):]
            helper = helper[:helper.index("\nend") + 4]
            self.assertIn('if type(value) ~= "number" and type(value) ~= "string" then', helper)
            self.assertLess(helper.index('type(value) ~= "number"'), helper.index("local n = tonumber(value)"))
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))
