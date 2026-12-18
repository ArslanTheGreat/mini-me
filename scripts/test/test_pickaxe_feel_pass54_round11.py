"""Pickaxe feel pass 54 round 11: ore-node impacts read warmer and larger (TEST ONLY)."""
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


class PickaxeFeelPass54Round11Test(unittest.TestCase):
    def test_round_11_ore_impact_star(self) -> None:
        j = code(JUICE)
        self.assertIn("oreImpactStarScale = 1.2,", j)
        self.assertIn("oreImpactStarWarm = 0.35,", j)
        c = code(CLIENT)
        star = c[c.index("local function impactStar(at: Vector3, colour: Color3, oreHit: boolean)"):c.index("local function impactDust(at: Vector3, colour: Color3)")]
        for s in (
            "if oreHit then",
            "local oreScale = tonumber(CONFIG.oreImpactStarScale) or 1.2",
            "size = size * oreScale",
            "local oreWarm = tonumber(CONFIG.oreImpactStarWarm) or 0.35",
            "starColour = starColour:Lerp(Color3.fromRGB(255, 214, 120), math.clamp(oreWarm, 0, 1))",
        ):
            self.assertIn(s, star)
        self.assertLess(star.index("if oreHit then"), star.index("size = size * oreScale"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
