"""Map pass 20 round 17: GirlCompanions keeps malformed girls and party entries in live state."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GirlCompanions.luau"
MAP = ROOT / "projects/hidden-gems/Client/GirlCompanions.luau"
class MapPass20Round17(unittest.TestCase):
    def test_state_is_sanitized_before_use(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("local function tableOf(value)", s)
            self.assertIn("local function sanitizeState()", s)
            self.assertIn("state.girls = tableOf(state.girls)", s)
            self.assertIn("state.party = tableOf(state.party)", s)
            redraw = s[s.index("local function redraw()"):s.index("local function refresh()")]
            self.assertIn("sanitizeState()", redraw)
            self.assertLess(redraw.index("sanitizeState()"), redraw.index("local key = table.concat(partyKey()"))
        # Origin 5a26db06c moved partySlotLimit above its callers in the map copy only; content is identical.
        self.assertEqual(sorted(BETA.read_text(encoding="utf-8").splitlines()), sorted(MAP.read_text(encoding="utf-8").splitlines()))
