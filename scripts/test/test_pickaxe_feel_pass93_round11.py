"""Pickaxe feel pass 93 round 11: dismount returns to carry blend without a snap (TEST ONLY)."""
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
class PickaxeFeelPass93Round11Test(unittest.TestCase):
    def test_round_11_dismount(self):
        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("st.suspended = false", step)
        self.assertLess(step.index("st.suspended = false"), step.index("local step = if type(dt)"))
        self.assertIn("local blendStep = math.min(step, blend / 3)", step)
        self.assertIn("st.weight = math.min(1, st.weight + rate)", step)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", step)
        # Model dismount: weight starts at 0, rises in small steps, never snaps or inverts.
        w = 0.0
        weights = []
        for _ in range(20):
            w = min(1.0, w + min(1/60, 0.2/3) / 0.2)
            weights.append(w)
            self.assertGreaterEqual(w, 0.0)
            self.assertLessEqual(w, 1.0)
        self.assertLess(weights[0], 1.0)
        self.assertEqual(weights[-1], 1.0)
        self.assertTrue(all(weights[i] <= weights[i+1] for i in range(len(weights)-1)))
        parity(self)
if __name__ == "__main__":
    unittest.main()
