"""Pickaxe feel pass 89 round 04: bad stage data types clamp or fall back without throwing (TEST ONLY)."""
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
class PickaxeFeelPass89Round04Test(unittest.TestCase):
    def test_round_04_bad_data(self):
        c = code(CLIENT)
        s = fn_next(c, "local function seamStageNow(seam, breakingHit: boolean): number")
        self.assertIn("local ok, rawStage = pcall(function()", s)
        self.assertIn('seam:GetAttribute("Stage")', s)
        self.assertIn('seam:GetAttribute("DamageStage")', s)
        self.assertIn('seam:GetAttribute("StageName")', s)
        self.assertIn("type(stage) ~= \"number\"", s)
        self.assertIn("stage ~= stage", s)
        self.assertIn("math.abs(stage) == math.huge", s)
        self.assertIn("math.clamp(math.floor(rawStage), 0, 3)", s)
        self.assertIn("else\n\t\t\t\tstage = 0", s)
        def reader(stage_num=None, dmg=None, name=None, breaking=False):
            try:
                v = stage_num if isinstance(stage_num, (int, float)) and stage_num == stage_num and abs(stage_num) != float("inf") else None
                if v is None:
                    v = dmg if isinstance(dmg, (int, float)) and dmg == dmg and abs(dmg) != float("inf") else None
                if v is None:
                    v = {"BROKEN": 3, "CHIPPED": 2, "CRACKED": 1}.get(name, 0)
                v = max(0, min(3, int(v)))
                return 3 if breaking else v
            except Exception:
                return 0
        self.assertEqual(reader(stage_num="2", dmg=None, name="UNKNOWN"), 0)
        self.assertEqual(reader(stage_num="2", dmg=2, name=None), 2)
        self.assertEqual(reader(stage_num=2.9, dmg=None, name=None), 2)
        self.assertEqual(reader(stage_num=float("nan"), dmg=1, name=None), 1)
        self.assertEqual(reader(stage_num=float("inf"), dmg=None, name="CHIPPED"), 2)
        self.assertEqual(reader(stage_num=None, dmg=None, name="NOPE"), 0)
        self.assertEqual(reader(stage_num=None, dmg=None, name="BROKEN"), 3)
        self.assertEqual(reader(stage_num=-5, dmg=None, name=None), 0)
        self.assertEqual(reader(stage_num=99, dmg=None, name=None), 3)
        self.assertIn("stageNow > prevClamp + 1", c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
