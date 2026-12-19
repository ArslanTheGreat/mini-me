"""Pickaxe feel pass 101 round 15: tier swap while stowed keeps carry weight and uses new tier geometry (TEST ONLY)."""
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
class PickaxeFeelPass101Round15Test(unittest.TestCase):
    def test_round_15_swap_stow(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_101", ct)
        self.assertIn("FEEL_PASS_101", jt)
        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn("local keepStow = stowedNow(st) and not thirdBeat", nt)
        self.assertIn("resolve(st)", nt)
        self.assertIn("if keepStow then", nt)
        self.assertIn("st.wasSwinging = false", nt)
        self.assertIn("st.weight = 1", nt)
        self.assertIn("st.shoulderWake = 1", nt)
        self.assertIn("st.swapAbort = false", nt)
        self.assertLess(nt.index("local keepStow"), nt.index("st.tierKey = tierNow"))
        self.assertLess(nt.index("resolve(st)"), nt.index("if keepStow then"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
