"""Pickaxe feel pass 90 round 02: carry swing stage reader order (TEST ONLY)."""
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
class Pass90Round02(unittest.TestCase):
    def test_round_02(self):
        c = code(CARRY)
        fc = c[c.index('function PickaxeCarry.swingStageFor'):c.index('function PickaxeCarry.isSwinging')]
        self.assertLess(c.index('function PickaxeCarry.swingStageFor'), c.index('function PickaxeCarry.isSwinging'))
        for s in ('character:GetAttribute("HG_ImpactStage")', 'value = character:GetAttribute("HG_ComboStage")', 'value = character:GetAttribute("HG_SwingStage")', 'pcall(function()', 'tonumber(raw)', 'math.clamp(math.floor(n), 1, 3)'):
            self.assertIn(s, fc)
        self.assertLess(fc.index('HG_ImpactStage'), fc.index('HG_ComboStage'))
        self.assertLess(fc.index('HG_ComboStage'), fc.index('HG_SwingStage'))
        for bad in ('GetAttribute("Stage")', 'GetAttribute("DamageStage")', 'GetAttribute("StageName")', 'SetAttribute'):
            self.assertNotIn(bad, fc)
if __name__ == "__main__":
    unittest.main()
