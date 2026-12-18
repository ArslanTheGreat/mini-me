"""Pickaxe feel pass 63 round 07: impactOreHit covers the whole impact flash (TEST ONLY)."""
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


class PickaxeFeelPass63Round07Test(unittest.TestCase):
    def test_round_07_impact_ore_lifecycle(self) -> None:
        c = code(CLIENT)
        impact = c[c.index("local function onImpact"):c.index("local function bindTool")]
        self.assertIn("state.impactOreHit = oreHit", impact)
        self.assertLess(impact.index('local oreHit = _tier == "ore"'), impact.index("state.impactOreHit = oreHit"))
        self.assertLess(impact.index("state.impactOreHit = oreHit"), impact.index('runFx("impact star", impactStar, at, colour, oreHit)'))
        self.assertLess(impact.index("state.impactOreHit = oreHit"), impact.index('runFx("dust", impactDust, at, colour)'))
        self.assertGreater(impact.index("state.impactOreHit = false"), impact.index("floatNumber(at, points, points >= 2)"))
        slice_after_break = impact[impact.index("state.impactBreaking = false"):impact.index("if not state.swingSlashDone then")]
        self.assertNotIn("state.impactOreHit = false", slice_after_break)
        self.assertIn("state.impactOreHit = false", impact[impact.index('runFx("impact frame", impactFrameFlash)'):])
        self.assertIn("state.impactOreHit = false", c[c.index("local function clearLook"):c.index("local function onImpact")])
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
