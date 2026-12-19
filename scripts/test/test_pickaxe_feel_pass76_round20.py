"""Pickaxe feel pass 76 round 20: pass 76 constants, pass 75 base flow and copies (TEST ONLY)."""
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
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass76Round20Test(unittest.TestCase):
    def test_round_20_constants_and_base(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_75 = 75", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_76 = 76", c)
        self.assertIn("PickaxeCarry.SHOULDER_WAKE_SECONDS = 0.12", c)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("feel = blendPoseState(st, feel, step)", s)
        self.assertIn('character:SetAttribute("HG_PickCarryBlend", math.floor(weight * 100) / 100)', s)
        self.assertIn('character:SetAttribute("HG_PickCarryHeadUp", if idleRest then 1 else 0)', s)
        for path, text in ((CARRY, c), (JUICE, code(JUICE)), (CLIENT, code(CLIENT))):
            self.assertNotIn(".Transform", text)
            self.assertNotIn("R15", text)
        self.assertIn("slashLingerCap = 1.10", code(JUICE))
        self.assertIn("slashCleanupPad = 0.05", code(JUICE))
        self.assertIn("impactBarCleanupPad = 0.03", code(JUICE))
        parity(self)
if __name__ == "__main__":
    unittest.main()
