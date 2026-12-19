"""Pickaxe feel pass 90 round 12: watchSeamStage signals and no writes (TEST ONLY)."""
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
class Pass90Round12(unittest.TestCase):
    def test_round_12(self):
        c = code(CLIENT)
        self.assertIn('local function swingStageNow', c)
        self.assertIn('[Juice] feel pass 90 ready:', raw(CLIENT))
        f = fn(c, 'local function watchSeamStage(seam)', 'local function slash(at: Vector3, colour: Color3)')
        self.assertNotIn('SetAttribute', f)
        self.assertEqual(f.count(':GetAttributeChangedSignal('), 3)
        for s in ('seam:GetAttributeChangedSignal("Stage")', 'seam:GetAttributeChangedSignal("StageName")', 'seam:GetAttributeChangedSignal("DamageStage")'):
            self.assertIn(s, f)
        for s in ('seam:GetAttribute("Stage")', 'seam:GetAttribute("DamageStage")', 'seam:GetAttribute("StageName")'):
            self.assertIn(s, f)
        self.assertNotIn('SetAttribute', c)
        self.assertIn('seamStageConns[seam] = conns', f)
if __name__ == "__main__":
    unittest.main()
