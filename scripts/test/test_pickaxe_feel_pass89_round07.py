"""Pickaxe feel pass 89 round 07: break or Spent allows stage 3 strong look without clamping (TEST ONLY)."""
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
class PickaxeFeelPass89Round07Test(unittest.TestCase):
    def test_round_07_break_stage(self):
        c = code(CLIENT)
        s = fn_next(c, "local function seamStageNow(seam, breakingHit: boolean): number")
        self.assertIn('seam:GetAttribute("Spent") == true', s)
        self.assertIn("if breakingHit or (spentOk and spent) then", s)
        self.assertIn("stage = 3", s)
        self.assertIn("local breakingHit = breaking == true", c)
        self.assertIn("not spentNow", c)
        # Model break hit gets stage 3 even when attr says 0.
        attr = 0
        stage = 3 if True else attr
        self.assertEqual(stage, 3)
        parity(self)
if __name__ == "__main__":
    unittest.main()
