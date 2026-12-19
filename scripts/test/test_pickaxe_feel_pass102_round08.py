"""Pickaxe feel pass 102 round 08: detach clears every carry and pose field before restore and drops state (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
class PickaxeFeelPass102Round08Test(unittest.TestCase):
    def test_round_08_detach_clean(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        d = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        for line in ("st.wasSwinging = false", "st.shoulderWake = 0", "st.returnHold = 0", "st.drop = 0", "st.swingLean = 0", "st.swingLift = 0", "st.weight = 0", "st.swapAbort = false", "st.suspended = false", "st.poseLift = 0", "st.poseBack = 0", "st.poseSide = 0", "st.poseDip = 0", "st.posePull = 0", "st.poseHeadLift = 0", "st.poseHeadBack = 0", "st.poseBend = 0"):
            self.assertIn(line, d)
        self.assertLess(d.index("st.wasSwinging = false"), d.index("restore(st)"))
        self.assertLess(d.index("st.weight = 0"), d.index("restore(st)"))
        self.assertLess(d.index("st.swapAbort = false"), d.index("restore(st)"))
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(st.character)", d)
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", d)
        self.assertLess(d.index("dropStrayRightGrip(st.arm, st.handle, st.tool)"), d.index("restore(st)"))
        self.assertIn("state = nil", d)
        self.assertGreater(d.index("state = nil"), d.index("restore(st)"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
