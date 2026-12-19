"""Pickaxe feel pass 57 round 12: the breaking blow scales the crack and shockwave ring read (TEST ONLY)."""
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


class PickaxeFeelPass57Round12Test(unittest.TestCase):
    def test_round_12_break_impact_pop(self) -> None:
        j = code(JUICE)
        self.assertIn("breakImpactScale = 1.25,", j)
        c = code(CLIENT)
        crack = c[c.index("local function impactCrack"):c.index("local function impactRing")]
        ring = c[c.index("local function impactRing"):c.index("local function onImpact")]
        impact = c[c.index("local function onImpact"):c.index("\nprint(")]
        for s in (
            "local breakingHit = state.impactBreaking == true",
            "local breakScale = math.clamp(finiteNumber(CONFIG.breakImpactScale, 1.25), 1, 1.6)",
            "length = length * breakScale",
            "width = width * breakScale",
        ):
            self.assertIn(s, crack)
        self.assertIn("local breakingHit = state.impactBreaking == true", ring)
        self.assertIn("size = size * breakScale", ring)
        self.assertIn("state.impactBreaking = breaking == true", impact)
        self.assertIn("state.impactBreaking = false", impact)
        self.assertLess(impact.index("state.impactBreaking = breaking == true"), impact.index('runFx("impact crack", impactCrack, at, colour, oreHit)'))
        self.assertLess(impact.index('runFx("impact ring", impactRing, at, colour, oreHit)'), impact.index("state.impactBreaking = false"))
        self.assertIn("impactBreaking = false,", c[c.index("local state = {"):c.index("local function clearLook")])
        self.assertIn("state.impactBreaking = false", c[c.index("local function clearLook"):c.index("local function pickNow")])
        self.assertIn("feel pass 57 ready: slash tip flare/tilt/lead heat, crack fork/white core, chip fall, break pop", c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
