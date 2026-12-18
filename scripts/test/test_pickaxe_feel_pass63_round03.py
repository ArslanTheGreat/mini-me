"""Pickaxe feel pass 63 round 03: break shade tier hint boost (TEST ONLY)."""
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


class PickaxeFeelPass63Round03Test(unittest.TestCase):
    def test_round_03_break_shade_tier_boost(self) -> None:
        j = code(JUICE)
        self.assertIn("breakShadeTierBoost = 0.04,", j)
        c = code(CLIENT)
        fn = c[c.index("local function breakShade"):c.index("local function onImpact")]
        for s in (
            "local shadeTierBoost = math.clamp(finiteNumber(CONFIG.breakShadeTierBoost, 0.04), 0, 0.2)",
            "shadeColour = shadeColour:Lerp(profileNow().glow, shadeTierBoost)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("shadeColour = shadeColour:Lerp(profileNow().glow, shadeTier)"), fn.index("local shadeTierBoost = math.clamp(finiteNumber(CONFIG.breakShadeTierBoost, 0.04), 0, 0.2)"))
        self.assertLess(fn.index("shadeColour = shadeColour:Lerp(profileNow().glow, shadeTierBoost)"), fn.index("part.Color = shadeColour"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
