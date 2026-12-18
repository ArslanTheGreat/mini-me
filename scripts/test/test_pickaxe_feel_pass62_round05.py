"""Pickaxe feel pass 62 round 05: weak spot has a white core (TEST ONLY)."""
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


class PickaxeFeelPass62Round05Test(unittest.TestCase):
    def test_round_05_weak_spot_white(self) -> None:
        j = code(JUICE)
        self.assertIn("weakSpotWhite = 0.22,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local core = math.clamp(finiteNumber(CONFIG.weakSpotWhite, 0.22), 0, 0.6)",
            "spotColour = spotColour:Lerp(Color3.fromRGB(255, 255, 255), core)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("spotColour = spotColour:Lerp(colour, tint)"), fn.index("local core = math.clamp(finiteNumber(CONFIG.weakSpotWhite, 0.22), 0, 0.6)"))
        self.assertLess(fn.index("spotColour = spotColour:Lerp(Color3.fromRGB(255, 255, 255), core)"), fn.index("part.Size = Vector3.new"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
