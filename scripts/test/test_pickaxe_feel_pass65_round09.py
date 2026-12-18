"""Pickaxe feel pass 65 round 09: impact star tier hint (TEST ONLY)."""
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


class PickaxeFeelPass65Round09Test(unittest.TestCase):
    def test_round_09_impact_star_tier_tint(self) -> None:
        j = code(JUICE)
        self.assertIn("impactStarTierTint = 0.04,", j)
        c = code(CLIENT)
        star = c[c.index("local function impactStar"):c.index("local function impactDust")]
        for s in (
            "local starTierTint = math.clamp(finiteNumber(CONFIG.impactStarTierTint, 0.04), 0, 0.2)",
            "bar.Color = bar.Color:Lerp(profileNow().glow, starTierTint)",
        ):
            self.assertIn(s, star)
        self.assertLess(star.index("bar.Color = bar.Color:Lerp(Color3.fromRGB(255, 255, 255), starCore)"), star.index("local starTierTint = math.clamp(finiteNumber(CONFIG.impactStarTierTint, 0.04), 0, 0.2)"))
        self.assertLess(star.index("bar.Color = bar.Color:Lerp(profileNow().glow, starTierTint)"), star.index("bar.Transparency = 0.05"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
