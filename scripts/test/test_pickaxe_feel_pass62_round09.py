"""Pickaxe feel pass 62 round 09: break shade picks up the held tier colour (TEST ONLY)."""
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


class PickaxeFeelPass62Round09Test(unittest.TestCase):
    def test_round_09_break_shade_tier(self) -> None:
        j = code(JUICE)
        self.assertIn("breakShadeTier = 0.10,", j)
        c = code(CLIENT)
        self.assertLess(c.index("local function profileNow"), c.index("local function breakShade"))
        fn = c[c.index("local function breakShade"):c.index("local function onImpact")]
        for s in (
            "local shadeTier = math.clamp(finiteNumber(CONFIG.breakShadeTier, 0.10), 0, 0.3)",
            "shadeColour = shadeColour:Lerp(profileNow().glow, shadeTier)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("shadeColour = shadeColour:Lerp(Color3.fromRGB(92, 82, 70), shadeEdge)"), fn.index("local shadeTier = math.clamp(finiteNumber(CONFIG.breakShadeTier, 0.10), 0, 0.3)"))
        self.assertLess(fn.index("shadeColour = shadeColour:Lerp(profileNow().glow, shadeTier)"), fn.index("part.Color = shadeColour"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
