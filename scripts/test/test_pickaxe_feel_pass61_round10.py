"""Pickaxe feel pass 61 round 10: the weak-spot shine picks up a little of the hit colour (TEST ONLY)."""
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


class PickaxeFeelPass61Round10Test(unittest.TestCase):
    def test_round_10_weak_spot_tint(self) -> None:
        j = code(JUICE)
        self.assertIn("weakSpotTint = 0.12,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local function weakSpot(at: Vector3, colour: Color3, seam, breakingHit: boolean)",
            "local tint = math.clamp(finiteNumber(CONFIG.weakSpotTint, 0.12), 0, 0.4)",
            "if typeof(colour) == \"Color3\" then",
            "spotColour = spotColour:Lerp(colour, tint)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local spotColour = if typeof(CONFIG.weakSpotColour)"), fn.index("spotColour = spotColour:Lerp(colour, tint)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
