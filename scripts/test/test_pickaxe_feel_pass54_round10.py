"""Pickaxe feel pass 54 round 10: hit impact puffs a little rock dust (TEST ONLY)."""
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


class PickaxeFeelPass54Round10Test(unittest.TestCase):
    def test_round_10_impact_dust(self) -> None:
        j = code(JUICE)
        for s in (
            "dust = true,",
            "dustCount = 4,",
            "dustSeconds = 0.36,",
            "dustSize = 0.22,",
            "dustColour = Color3.fromRGB(150, 138, 122),",
        ):
            self.assertIn(s, j)
        c = code(CLIENT)
        for s in (
            "local function impactDust(at: Vector3, colour: Color3)",
            'puff.Name = "HG_HitDust"',
            "local spin = math.rad((os.clock() * 53 + i * 37) % 360)",
            "local dir = Vector3.new(math.cos(spin), 0.6 + (i % 3) * 0.15, math.sin(spin))",
            'runFx("dust", impactDust, at, colour)',
        ):
            self.assertIn(s, c)
        impact = c[c.index("local function onImpact(at, _tier, hitColour, breaking)"):c.index("local function bindTool(tool)")]
        self.assertLess(impact.index('runFx("impact star", impactStar, at, colour, oreHit)'), impact.index('runFx("dust", impactDust, at, colour)'))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
