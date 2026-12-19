"""Pickaxe feel pass 101 round 18: juice bind uses held tier key and applies tier before tool field (TEST ONLY)."""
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
class PickaxeFeelPass101Round18Test(unittest.TestCase):
    def test_round_18_bind_tier(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_101", ct)
        self.assertIn("FEEL_PASS_101", jt)
        b = nblock(j, "local function bindTool(tool)")
        self.assertIn("local tierNow = tierKeyOf(tool)", b)
        self.assertIn("local toolChanged = state.tool ~= nil and state.tool ~= tool", b)
        self.assertIn("if state.tierKey ~= tierNow or toolChanged then", b)
        self.assertIn("applyTierNow(tierNow, toolChanged)", b)
        self.assertIn("state.tierKey = tierKeyOf(tool)", b)
        a = nblock(j, "local function applyTierNow")
        self.assertIn("state.tierKey = key", a)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", a)
        self.assertIn("clearLook()", a)
        parity(self)
if __name__ == "__main__":
    unittest.main()
