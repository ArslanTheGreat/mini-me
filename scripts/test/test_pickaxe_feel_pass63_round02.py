"""Pickaxe feel pass 63 round 02: weak spot white edge restored (TEST ONLY)."""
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


class PickaxeFeelPass63Round02Test(unittest.TestCase):
    def test_round_02_weak_spot_edge_white(self) -> None:
        j = code(JUICE)
        self.assertIn("weakSpotEdgeWhite = 0.04,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local edgeWhite = math.clamp(finiteNumber(CONFIG.weakSpotEdgeWhite, 0.04), 0, 0.2)",
            "spotColour = spotColour:Lerp(Color3.fromRGB(255, 248, 232), edgeWhite)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("spotColour = spotColour:Lerp(profileNow().glow, tierBoost)"), fn.index("local edgeWhite = math.clamp(finiteNumber(CONFIG.weakSpotEdgeWhite, 0.04), 0, 0.2)"))
        self.assertLess(fn.index("spotColour = spotColour:Lerp(Color3.fromRGB(255, 248, 232), edgeWhite)"), fn.index("part.Size = Vector3.new"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
