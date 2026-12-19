"""Pickaxe feel pass 90 round 04: carry pass 90 ready print (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
PICK = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "client/Tools.luau"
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
class Pass90Round04(unittest.TestCase):
    def test_round_04(self):
        r = raw(CARRY)
        lines = [l for l in r.splitlines() if '[Carry] feel pass 90 ready:' in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(r.index('[Carry] feel pass 83 ready:'), r.index('[Carry] feel pass 90 ready:'))
        for word in ('agrees with juice passes 86-89', 'HG_ImpactStage, HG_ComboStage then HG_SwingStage', 'equip, unequip, tier swap, respawn and cancel', 'never write or clear seam Stage, DamageStage or StageName'):
            self.assertIn(word, lines[0])
        self.assertIn('PickaxeCarry.FEEL_PASS_90 = 90', code(CARRY))
if __name__ == "__main__":
    unittest.main()
