"""Pickaxe feel pass 58 round 09: the star flash tilts a few degrees so it reads hand-struck (TEST ONLY)."""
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


class PickaxeFeelPass58Round09Test(unittest.TestCase):
    def test_round_09_star_tilt(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_58 = 58", j)
        self.assertIn("impactStarTilt = 12,", j)
        c = code(CLIENT)
        star = c[c.index("local function impactStar"):c.index("local function impactDust")]
        for s in (
            "local roll = (os.clock() * 137) % 360",
            "local starTilt = math.clamp(finiteNumber(CONFIG.impactStarTilt, 12), 0, 30)",
            "bar.CFrame = basis * CFrame.Angles(0, 0, math.rad(45 + angle + roll))",
            "bar.CFrame = bar.CFrame * CFrame.Angles(0, 0, math.rad(starTilt))",
        ):
            self.assertIn(s, star)
        self.assertLess(star.index("local roll = (os.clock() * 137) % 360"), star.index("local starTilt = math.clamp(finiteNumber(CONFIG.impactStarTilt, 12), 0, 30)"))
        self.assertLess(star.index("bar.CFrame = basis * CFrame.Angles(0, 0, math.rad(45 + angle + roll))"), star.index("bar.CFrame = bar.CFrame * CFrame.Angles(0, 0, math.rad(starTilt))"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
