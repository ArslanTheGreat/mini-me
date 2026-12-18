"""Pickaxe feel pass 59 round 09: the star flash core mixes toward white so it pops off dark rock (TEST ONLY)."""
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


class PickaxeFeelPass59Round09Test(unittest.TestCase):
    def test_round_09_star_core(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_59 = 59", j)
        self.assertIn("impactStarCore = 0.16,", j)
        c = code(CLIENT)
        star = c[c.index("local function impactStar"):c.index("local function impactDust")]
        for s in (
            "bar.Color = starColour",
            "local starCore = math.clamp(finiteNumber(CONFIG.impactStarCore, 0.16), 0, 0.5)",
            "bar.Color = bar.Color:Lerp(Color3.fromRGB(255, 255, 255), starCore)",
        ):
            self.assertIn(s, star)
        self.assertLess(star.index("bar.Color = starColour"), star.index("local starCore = math.clamp(finiteNumber(CONFIG.impactStarCore, 0.16), 0, 0.5)"))
        self.assertLess(star.index("bar.CFrame = bar.CFrame * CFrame.Angles(0, 0, math.rad(starTilt))"), star.index("local starCore = math.clamp(finiteNumber(CONFIG.impactStarCore, 0.16), 0, 0.5)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
