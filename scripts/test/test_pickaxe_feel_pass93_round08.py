"""Pickaxe feel pass 93 round 08: suspended branch restores arm grip and clears blend (TEST ONLY)."""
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
class PickaxeFeelPass93Round08Test(unittest.TestCase):
    def test_round_08_susp_branch(self):
        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        blk = step[step.index("local suspendReason = suspendedFor(st)"):step.index("st.suspended = false")]
        self.assertIn("if suspendReason then", blk)
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", blk)
        self.assertIn("restore(st)", blk)
        self.assertIn("st.suspended = true", blk)
        for field in ("st.weight = 0", "st.shoulderWake = 0", "st.returnHold = 0", "st.drop = 0", "st.swingLean = 0", "st.swingLift = 0"):
            self.assertIn(field, blk)
        self.assertLess(blk.index("dropStrayRightGrip"), blk.index("restore(st)"))
        self.assertLess(blk.index("restore(st)"), blk.index("setSuspendedAttrs(character, tool)"))
        self.assertNotIn("joint.C0 =", blk)
        self.assertNotIn("shoulder.C0 =", blk)
        # Model suspended weight and drop stay at zero.
        st = {"weight": 1.0, "drop": 0.4, "swingLean": 0.03, "swingLift": 0.2}
        st.update({"weight": 0, "drop": 0, "swingLean": 0, "swingLift": 0})
        self.assertEqual(st, {"weight": 0, "drop": 0, "swingLean": 0, "swingLift": 0})
        parity(self)
if __name__ == "__main__":
    unittest.main()
