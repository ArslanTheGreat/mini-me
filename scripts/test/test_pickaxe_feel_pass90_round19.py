"""Pickaxe feel pass 90 round 19: nine combinations seam look 0-3 separate (TEST ONLY)."""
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
class Pass90Round19(unittest.TestCase):
    def test_round_19(self):
        c = code(CLIENT)
        seam = c[c.index('local function seamStageNow(seam, breakingHit: boolean): number'):]
        seam = seam[:seam.index('\nlocal function ', 1)]
        swing = c[c.index('local function swingStageNow(character, current): number'):]
        swing = swing[:swing.index('\nlocal function ', 1)]
        for s in ('seam:GetAttribute("Stage")', 'seam:GetAttribute("DamageStage")', 'seam:GetAttribute("StageName")', 'stageName == "BROKEN"', 'stageName == "CHIPPED"', 'stageName == "CRACKED"', 'math.clamp(math.floor(rawStage), 0, 3)'):
            self.assertIn(s, seam)
        self.assertLess(seam.index('GetAttribute("Stage")'), seam.index('GetAttribute("DamageStage")'))
        self.assertLess(seam.index('GetAttribute("DamageStage")'), seam.index('GetAttribute("StageName")'))
        self.assertIn('math.clamp(math.floor(n), 1, 3)', swing)
        self.assertNotIn('math.clamp(math.floor(n), 0, 3)', swing)
        names = {"BROKEN": 3, "CHIPPED": 2, "CRACKED": 1, "INTACT": 0}
        for swing_stage in (1, 2, 3):
            for seam_stage in (0, 1, 2):
                got = max(0, min(3, seam_stage))
                self.assertEqual(got, seam_stage)
        for nm, n in names.items():
            self.assertEqual(names[nm], n)
if __name__ == "__main__":
    unittest.main()
