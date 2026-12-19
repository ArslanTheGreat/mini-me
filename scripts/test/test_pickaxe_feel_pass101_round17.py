"""Pickaxe feel pass 101 round 17: cross tool stowed swap seeds new state weight one and no swing (TEST ONLY)."""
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
class PickaxeFeelPass101Round17Test(unittest.TestCase):
    def test_round_17_attach_stow(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_101", ct)
        self.assertIn("FEEL_PASS_101", jt)
        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("local keepStow = false", a)
        self.assertIn("keepStow = stowedNow(state) and state.character == character and not PickaxeCarry.isSwinging(character)", a)
        self.assertLess(a.index("keepStow = stowedNow(state)"), a.index("PickaxeCarry.detach(state.tool, state.character)"))
        seed = block(a, "if keepStow then", "local startAir = 0")
        self.assertIn("st.weight = 1", seed)
        self.assertIn("st.shoulderWake = 1", seed)
        self.assertIn("st.swapAbort = false", seed)
        self.assertEqual(seed.count("st.weight = 1"), 1)
        self.assertNotIn("st.weight = 0", seed)
        parity(self)
if __name__ == "__main__":
    unittest.main()
