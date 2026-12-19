"""Pickaxe feel pass 100 round 05: carry noteTierChange detects third beat and sets swapAbort (TEST ONLY)."""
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
class PickaxeFeelPass100Round05Test(unittest.TestCase):
    def test_round_05_swap_abort(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_100", ct)
        self.assertIn("FEEL_PASS_100", jt)
        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn("local thirdBeat = thirdBeatActive(character)", nt)
        self.assertIn("st.swapAbort = thirdBeat", nt)
        self.assertLess(nt.index("local thirdBeat = thirdBeatActive(character)"), nt.index("st.tierKey = tierNow"))
        self.assertIn("if thirdBeat then", nt)
        self.assertIn("restore(st)", nt)
        parity(self)
if __name__ == "__main__":
    unittest.main()
