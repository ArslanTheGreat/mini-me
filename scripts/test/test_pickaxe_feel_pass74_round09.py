"""Pickaxe feel pass 74 round 09: stronger impact preserved with idle head up guard (TEST ONLY)."""
from __future__ import annotations
import math, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
class PickaxeFeelPass74Round09Test(unittest.TestCase):
    def test_round_09_impact_preserved_and_guard(self):
        j = code(JUICE)
        c = code(CARRY)
        for s in ("impactStarPunch = 0.08", "impactFramePop = 0.18", "impactBarPop = 0.15", "impactHoldAdd = 0.015"):
            self.assertIn(s, j)
        self.assertIn("PickaxeCarry.REST_WORLD_UP_MIN = 0.45", c)
        self.assertIn("if restHeadWorld.Y < restWorldUpMin or restHeadWorld.Magnitude < 0.05 then", c)
        self.assertIn("restHeadWorld = torsoRot:VectorToWorldSpace(restHeadTorso.Unit)", c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
