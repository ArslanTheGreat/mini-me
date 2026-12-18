"""Pickaxe feel pass 64 round 01: weak spot tier mix calmed (TEST ONLY)."""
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


class PickaxeFeelPass64Round01Test(unittest.TestCase):
    def test_round_01_weak_spot_tier_calm(self) -> None:
        j = code(JUICE)
        self.assertIn("weakSpotTierCalm = 0.06,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local tierCalm = math.clamp(finiteNumber(CONFIG.weakSpotTierCalm, 0.06), 0, 0.2)",
            "spotColour = spotColour:Lerp(Color3.fromRGB(255, 244, 226), tierCalm)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("spotColour = spotColour:Lerp(Color3.fromRGB(255, 248, 232), edgeWhite)"), fn.index("local tierCalm = math.clamp(finiteNumber(CONFIG.weakSpotTierCalm, 0.06), 0, 0.2)"))
        self.assertLess(fn.index("spotColour = spotColour:Lerp(Color3.fromRGB(255, 244, 226), tierCalm)"), fn.index("part.Size = Vector3.new"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
