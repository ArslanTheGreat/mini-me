"""Pickaxe feel pass 93 round 20: scope parity protected files and no SetAttribute in juice (TEST ONLY)."""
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
class PickaxeFeelPass93Round20Test(unittest.TestCase):
    def test_round_20_scope(self):
        c = code(CLIENT)
        carry = code(CARRY)
        self.assertEqual(c.count("SetAttribute"), 0)
        self.assertNotIn('SetAttribute("HG_Riding"', carry)
        self.assertNotIn('SetAttribute("HG_Riding"', c)
        self.assertIn('player:GetAttribute("HG_Riding")', carry)
        self.assertIn('player:GetAttribute("HG_Riding")', c)
        self.assertIn('player:SetAttribute("HG_Riding", true)', raw(HOVER))
        self.assertIn("local FEEL_PASS_93 = 93", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_93 = 93", carry)
        # Protected files keep their content checks: no pass 93 marker in them.
        self.assertNotIn("FEEL_PASS_93", raw(JUICE))
        self.assertNotIn("FEEL_PASS_93", raw(SERVER))
        # Map server copy of hoverboard is not in this lane; read only.
        map_hover = MAP / "Server/Hoverboard.luau"
        if map_hover.exists():
            self.assertEqual(raw(map_hover), raw(HOVER))
        parity(self)
if __name__ == "__main__":
    unittest.main()
