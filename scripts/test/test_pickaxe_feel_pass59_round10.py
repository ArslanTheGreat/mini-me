"""Pickaxe feel pass 59 round 10: the shockwave ring mixes toward white so it reads clean on dark rock (TEST ONLY)."""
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


class PickaxeFeelPass59Round10Test(unittest.TestCase):
    def test_round_10_ring_white(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_59 = 59", j)
        self.assertIn("impactRingWhite = 0.10,", j)
        c = code(CLIENT)
        ring = c[c.index("local function impactRing"):c.index("local function onImpact")]
        for s in (
            "local breakScale = math.clamp(finiteNumber(CONFIG.breakImpactScale, 1.25), 1, 1.6)",
            "local ringWhite = math.clamp(finiteNumber(CONFIG.impactRingWhite, 0.10), 0, 0.4)",
            "ringColour = ringColour:Lerp(Color3.fromRGB(255, 255, 255), ringWhite)",
        ):
            self.assertIn(s, ring)
        self.assertLess(ring.index("size = size * breakScale"), ring.index("local ringWhite = math.clamp(finiteNumber(CONFIG.impactRingWhite, 0.10), 0, 0.4)"))
        self.assertLess(ring.index("local ringWhite = math.clamp(finiteNumber(CONFIG.impactRingWhite, 0.10), 0, 0.4)"), ring.index("slot.token += 1"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
