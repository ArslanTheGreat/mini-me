"""Pickaxe feel pass 72 round 10: impact pop first vs follow (TEST ONLY)."""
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
class PickaxeFeelPass72Round10Test(unittest.TestCase):
    def test_round_10_impact_pop(self) -> None:
        j = code(JUICE)
        for s in ("impactPopBoost = 0.15,", "impactFirstPop = 0.20,", "impactFollowPop = 0.10,"):
            self.assertIn(s, j)
        c = code(CLIENT)
        fn = c[c.index("local function impactStar"):c.index("local function impactDust")]
        for s in (
            "local impactPopBoost = math.clamp(finiteNumber(CONFIG.impactPopBoost, 0.15), 0, 0.4)",
            "local impactFirstPop = math.clamp(finiteNumber(CONFIG.impactFirstPop, 0.20), 0, 0.4)",
            "local impactFollowPop = math.clamp(finiteNumber(CONFIG.impactFollowPop, 0.10), 0, 0.4)",
            "size = size * (1 + impactPopBoost + (if type(state.hitHeat) == \"number\" and state.hitHeat > 0.04 then impactFollowPop else impactFirstPop))",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("size = size * oreScale"), fn.index("local impactPopBoost"))
        self.assertLess(fn.index("size = size * (1 + impactPopBoost"), fn.index("slot.token += 1"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
