"""Pickaxe feel pass 100 round 08: carry step keeps swapAbort through old third beat and clears after idle (TEST ONLY)."""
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
class PickaxeFeelPass100Round08Test(unittest.TestCase):
    def test_round_08_abort_hold(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_100", ct)
        self.assertIn("FEEL_PASS_100", jt)
        s = block(c, "local phaseNow = character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR)", "if phaseNow == PickaxeCarry.COMBO_ACTIVE")
        self.assertIn("if st.swapAbort and phaseNow ~= PickaxeCarry.COMBO_ACTIVE and not PickaxeCarry.isSwinging(character) then", s)
        self.assertIn("st.swapAbort = false", s)
        self.assertLess(s.index("if st.swapAbort"), s.index("st.swapAbort = false"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
