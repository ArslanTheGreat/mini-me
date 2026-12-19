"""Pickaxe feel pass 90 round 16: carry never writes seam attributes (TEST ONLY)."""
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
class Pass90Round16(unittest.TestCase):
    def test_round_16(self):
        c = code(CARRY)
        dumped = re.findall(r'SetAttribute\("([^"]+)"', c)
        self.assertTrue(dumped)
        for name in dumped:
            self.assertTrue(name == 'HG_PickCarry' or name == 'HG_PickSwingReset' or name.startswith('HG_PickCarry'), name)
        for bad in ('Stage', 'DamageStage', 'StageName', 'HG_ComboStage', 'HG_ImpactStage', 'HG_SwingStage'):
            self.assertFalse(any(bad == n for n in dumped), bad)
        self.assertNotIn(':SetAttribute("HG_ComboStage"', c)
        self.assertNotIn(':SetAttribute("HG_SwingStage"', c)
        self.assertNotIn(':SetAttribute("HG_ImpactStage"', c)
        self.assertEqual(c.count('SetAttribute("Stage"'), 0)
        self.assertEqual(c.count('SetAttribute("DamageStage"'), 0)
        self.assertEqual(c.count('SetAttribute("StageName"'), 0)
        self.assertIn('PickaxeCarry.SEAM_STAGE_ATTRS = { "Stage", "DamageStage", "StageName" }', c)
if __name__ == "__main__":
    unittest.main()
