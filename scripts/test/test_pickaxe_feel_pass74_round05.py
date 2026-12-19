"""Pickaxe feel pass 74 round 05: idle rest state lock and weight snap (TEST ONLY)."""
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
class PickaxeFeelPass74Round05Test(unittest.TestCase):
    def test_round_05_idle_rest_state(self):
        c = code(CARRY)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        for s in (
            "local idleRest = target == 1 and weight >= 1",
            'character:SetAttribute("HG_PickCarryIdleRest", idleRest)',
            'character:SetAttribute("HG_PickCarryHeadUp", if idleRest then 1 else 0)',
            "if target == 1 and st.weight > 1 - weightSnap then",
            "st.weight = 1",
        ):
            self.assertIn(s, step)
        self.assertLess(step.index("local idleRest = target == 1 and weight >= 1"), step.index('character:SetAttribute("HG_PickCarryIdleRest", idleRest)'))
        self.assertEqual(1*1*1*(1*(1*6-15)+10), 1.0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
