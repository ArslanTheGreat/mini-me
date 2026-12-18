"""Pickaxe feel pass 54 round 09: hit impact draws a short pooled star (TEST ONLY)."""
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


class PickaxeFeelPass54Round09Test(unittest.TestCase):
    def test_round_09_impact_star(self) -> None:
        j = code(JUICE)
        for s in (
            "impactStar = true,",
            "impactStarSeconds = 0.14,",
            "impactStarSize = 0.9,",
            "impactStarWidth = 0.12,",
            "impactStarColour = Color3.fromRGB(255, 246, 228),",
        ):
            self.assertIn(s, j)
        c = code(CLIENT)
        for s in (
            "local function impactStar(at: Vector3, colour: Color3, oreHit: boolean)",
            "local starSlot = { parts = {}, token = 0, tweens = {} }",
            'bar.Name = "HG_HitStar"',
            "local roll = (os.clock() * 137) % 360",
            "bar.CFrame = basis * CFrame.Angles(0, 0, math.rad(45 + angle + roll))",
            'runFx("impact star", impactStar, at, colour, oreHit)',
        ):
            self.assertIn(s, c)
        impact = c[c.index("local function onImpact(at, _tier, hitColour, breaking)"):c.index("local function bindTool(tool)")]
        self.assertIn('local oreHit = _tier == "ore"', impact)
        self.assertIn('runFx("impact star", impactStar, at, colour, oreHit)', impact)
        self.assertLess(impact.index('local oreHit = _tier == "ore"'), impact.index('runFx("impact star", impactStar, at, colour, oreHit)'))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
