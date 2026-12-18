"""Pickaxe feel pass 62 round 06: weak spot picks up the held tier colour (TEST ONLY)."""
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


class PickaxeFeelPass62Round06Test(unittest.TestCase):
    def test_round_06_weak_spot_tier_tint(self) -> None:
        j = code(JUICE)
        self.assertIn("weakSpotTierTint = 0.08,", j)
        c = code(CLIENT)
        self.assertLess(c.index("local function profileNow"), c.index("local function weakSpot"))
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local tierTint = math.clamp(finiteNumber(CONFIG.weakSpotTierTint, 0.08), 0, 0.3)",
            "spotColour = spotColour:Lerp(profileNow().glow, tierTint)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("spotColour = spotColour:Lerp(Color3.fromRGB(255, 255, 255), core)"), fn.index("local tierTint = math.clamp(finiteNumber(CONFIG.weakSpotTierTint, 0.08), 0, 0.3)"))
        self.assertLess(fn.index("spotColour = spotColour:Lerp(profileNow().glow, tierTint)"), fn.index("part.Size = Vector3.new"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
