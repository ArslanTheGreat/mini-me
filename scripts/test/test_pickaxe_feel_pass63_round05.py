"""Pickaxe feel pass 63 round 05: ore break shade reads warm (TEST ONLY)."""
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


class PickaxeFeelPass63Round05Test(unittest.TestCase):
    def test_round_05_ore_break_shade_warm(self) -> None:
        j = code(JUICE)
        self.assertIn("oreBreakShadeWarm = 0.10,", j)
        c = code(CLIENT)
        fn = c[c.index("local function breakShade"):c.index("local function onImpact")]
        for s in (
            "if state.impactOreHit == true then",
            "local oreWarm = math.clamp(finiteNumber(CONFIG.oreBreakShadeWarm, 0.10), 0, 0.3)",
            "shadeColour = shadeColour:Lerp(Color3.fromRGB(255, 214, 120), oreWarm)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("shadeColour = shadeColour:Lerp(profileNow().glow, shadeTierBoost)"), fn.index("local oreWarm = math.clamp(finiteNumber(CONFIG.oreBreakShadeWarm, 0.10), 0, 0.3)"))
        self.assertLess(fn.index("shadeColour = shadeColour:Lerp(Color3.fromRGB(255, 214, 120), oreWarm)"), fn.index("part.Color = shadeColour"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
