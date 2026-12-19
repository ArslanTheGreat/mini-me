"""Pickaxe feel pass 88 round 01: seam stage reader uses Stage, DamageStage and StageName (TEST ONLY)."""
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
class PickaxeFeelPass88Round01Test(unittest.TestCase):
    def test_round_01_stage_reader(self):
        c = code(CLIENT)
        s = fn_next(c, "local function seamStageNow(seam, breakingHit: boolean): number")
        self.assertIn('seam:GetAttribute("Stage")', s)
        self.assertIn('seam:GetAttribute("DamageStage")', s)
        self.assertIn('seam:GetAttribute("StageName")', s)
        for name in ('"BROKEN"', '"CHIPPED"', '"CRACKED"'):
            self.assertIn(name, s)
        self.assertIn("math.clamp(math.floor(rawStage), 0, 3)", s)
        self.assertIn('seam:GetAttribute("Spent") == true', s)
        # Model stage name fallback and clamp.
        def stage(stage_num=None, dmg=None, name=None, breaking=False):
            v = stage_num if isinstance(stage_num, (int, float)) else dmg
            if not isinstance(v, (int, float)):
                v = {"BROKEN": 3, "CHIPPED": 2, "CRACKED": 1}.get(name, 0)
            v = max(0, min(3, int(v)))
            return 3 if breaking else v
        self.assertEqual(stage(name="INTACT"), 0)
        self.assertEqual(stage(name="CRACKED"), 1)
        self.assertEqual(stage(name="CHIPPED"), 2)
        self.assertEqual(stage(name="BROKEN"), 3)
        self.assertEqual(stage(dmg=2), 2)
        self.assertEqual(stage(stage_num=1, breaking=True), 3)
        parity(self)
if __name__ == "__main__":
    unittest.main()
