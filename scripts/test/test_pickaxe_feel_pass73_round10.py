"""Pickaxe feel pass 73 round 10: stronger impact star punch (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
class PickaxeFeelPass73Round10Test(unittest.TestCase):
    def test_round_10_impact_star_punch(self) -> None:
        j = code(JUICE)
        self.assertIn("impactStarPunch = 0.08,", j)
        c = code(CLIENT)
        fn = c[c.index("local function impactStar"):c.index("local function impactDust")]
        for s in (
            "local impactStarPunch = math.clamp(finiteNumber(CONFIG.impactStarPunch, 0.08), 0, 0.4)",
            "size = size * (1 + impactStarPunch)",
        ):
            self.assertIn(s, fn)
        old = "size = size * (1 + impactPopBoost + (if type(state.hitHeat) == \"number\" and state.hitHeat > 0.04 then impactFollowPop else impactFirstPop))"
        self.assertLess(fn.index(old), fn.index("local impactStarPunch"))
        self.assertLess(fn.index("size = size * (1 + impactStarPunch)"), fn.index("slot.token += 1"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
