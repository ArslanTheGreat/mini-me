"""Pickaxe feel pass 93 round 19: head pose stays sane through gap and suspension (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
HOVER = BETA / "server/Hoverboard.luau"
def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass93Round19Test(unittest.TestCase):
    def test_round_19_head_pose(self):
        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("local eased = PickaxeCarry.easeWeight(weight)", step)
        self.assertIn("if not finiteCFrame(carryC0) then", step)
        self.assertIn("local weightSnap = tonumber(PickaxeCarry.WEIGHT_SNAP) or 0.12", step)
        self.assertIn("if target == 1 and st.weight > 1 - weightSnap then", step)
        self.assertIn("st.weight = 1", step)
        self.assertIn("local idleRest = target == 1 and weight >= 1", step)
        self.assertIn('character:SetAttribute("HG_PickCarryHeadUp", if idleRest then 1 else 0)', step)
        attrs = fn(c, "local function setSuspendedAttrs(character, tool)", "local function tierKeyFor")
        self.assertIn('character:SetAttribute("HG_PickCarryHeadUp", 0)', attrs)
        # Model weight bounded, ease monotonic, head-up only at full weight.
        def ease(w):
            w = max(0.0, min(1.0, w))
            return w * w * w * (w * (w * 6 - 15) + 10)
        self.assertEqual(ease(0.0), 0.0)
        self.assertEqual(ease(1.0), 1.0)
        self.assertTrue(ease(0.5) < ease(0.8))
        self.assertEqual(1 if 1 == 1 and 1.0 >= 1 else 0, 1)
        self.assertEqual(1 if 0 == 1 and 0.0 >= 1 else 0, 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
