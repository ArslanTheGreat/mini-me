"""Pickaxe feel pass 64 round 07: ore flag cleared at the top of onImpact (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass64Round07Test(unittest.TestCase):
    def test_round_07_ore_flag_top_clear(self) -> None:
        c = code(CLIENT)
        self.assertIn("local function clearOreCue()\n\tstate.impactOreHit = false\nend", c)
        impact = c[c.index("local function onImpact"):c.index("local function bindTool")]
        self.assertIn("clearOreCue()", impact)
        first_clear = impact.index("clearOreCue()")
        self.assertLess(first_clear, impact.index('if type(CONFIG) ~= "table" then'))
        self.assertLess(first_clear, impact.index("local duplicate"))
        self.assertLess(first_clear, impact.index("state.impactOreHit = oreHit"))
        self.assertLess(impact.index('local oreHit = _tier == "ore"'), impact.index("state.impactOreHit = oreHit"))
        self.assertGreater(impact.index("state.impactOreHit = false"), impact.index("floatNumber(at, points, points >= 2)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
