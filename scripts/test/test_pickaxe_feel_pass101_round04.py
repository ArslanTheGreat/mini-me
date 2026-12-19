"""Pickaxe feel pass 101 round 04: death callback clears lean drop lift weight swapAbort and all pose fields (TEST ONLY)."""
from __future__ import annotations
import hashlib, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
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
class PickaxeFeelPass101Round04Test(unittest.TestCase):
    def test_round_04_death_pose(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_101", ct)
        self.assertIn("FEEL_PASS_101", jt)
        died = block(c, "local dying = state", "st.diedConn = diedConn")
        for line in ("dying.shoulderWake = 0", "dying.returnHold = 0", "dying.drop = 0", "dying.swingLean = 0", "dying.swingLift = 0", "dying.weight = 0", "dying.swapAbort = false", "dying.poseLift = 0", "dying.poseBack = 0", "dying.poseSide = 0", "dying.poseDip = 0", "dying.posePull = 0", "dying.poseHeadLift = 0", "dying.poseHeadBack = 0", "dying.poseBend = 0"):
            self.assertIn(line, died)
        self.assertLess(died.index("dying.wasSwinging = false"), died.index("PickaxeCarry.detach(tool, character)"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
