"""Pickaxe feel pass 100 round 09: carry step abort forces rest target and stage one with no stuck lean (TEST ONLY)."""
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
class PickaxeFeelPass100Round09Test(unittest.TestCase):
    def test_round_09_abort_rest(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_100", ct)
        self.assertIn("FEEL_PASS_100", jt)
        s = block(c, "local swingingNow = PickaxeCarry.isSwinging(character)", "local rhythm = PickaxeCarry.rhythmFor(rawStage)")
        self.assertIn("if st.swapAbort then\n\t\tswingingNow = false\n\tend", s.replace("\\t", "\t"))
        self.assertIn("local target = if st.swapAbort then 1 else PickaxeCarry.targetFor(st.tool, st.character)", s)
        self.assertIn("if st.swapAbort then\n\t\trawStage = 1", s.replace("\\t", "\t"))
        self.assertIn("rawStage = PickaxeCarry.swingStageFor(character, rawStage)", s)
        parity(self)
if __name__ == "__main__":
    unittest.main()
