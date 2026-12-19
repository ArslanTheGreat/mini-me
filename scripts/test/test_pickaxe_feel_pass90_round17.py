"""Pickaxe feel pass 90 round 17: attribute namespaces do not clash (TEST ONLY)."""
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
class Pass90Round17(unittest.TestCase):
    def test_round_17(self):
        carry = code(CARRY)
        client = code(CLIENT)
        self.assertIn('PickaxeCarry.SWING_STAGE_ATTRS = { "HG_ImpactStage", "HG_ComboStage", "HG_SwingStage" }', carry)
        self.assertIn('PickaxeCarry.SEAM_STAGE_ATTRS = { "Stage", "DamageStage", "StageName" }', carry)
        dumped = set(re.findall(r'SetAttribute\("([^"]+)"', carry))
        for name in ('Stage', 'DamageStage', 'StageName', 'HG_ImpactStage', 'HG_ComboStage', 'HG_SwingStage'):
            self.assertNotIn(name, dumped)
        self.assertFalse(any('Seam' in name or name.startswith('Boofy') for name in dumped))
        self.assertNotIn('SetAttribute', client)
        self.assertIn('local function swingStageNow', client)
        self.assertIn('local function seamStageNow', client)
        self.assertLess(client.index('local function swingStageNow'), client.index('local function seamStageNow'))
if __name__ == "__main__":
    unittest.main()
