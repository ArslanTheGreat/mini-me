"""Pickaxe feel pass 89 round 13: watchSeamStage listens to Stage, DamageStage and StageName for reset (TEST ONLY)."""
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
class PickaxeFeelPass89Round13Test(unittest.TestCase):
    def test_round_13_watch_reset(self):
        c = code(CLIENT)
        watch = fn_next(c, "local function watchSeamStage(seam)")
        self.assertIn('seam:GetAttributeChangedSignal("Stage"):Connect(onChange)', watch)
        self.assertIn('seam:GetAttributeChangedSignal("StageName"):Connect(onChange)', watch)
        self.assertIn('seam:GetAttributeChangedSignal("DamageStage"):Connect(onChange)', watch)
        self.assertIn("st == 0 or dmg == 0 or nm == \"INTACT\"", watch)
        self.assertIn("seamHits[seam] = nil", watch)
        self.assertIn("seamStageSeen[seam] = nil", watch)
        self.assertIn("clearStageSlot(slot)", watch)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("watchSeamStage(hitSeam)", imp)
        self.assertLess(imp.index("watchSeamStage(hitSeam)"), imp.index("if slotNow == nil then"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
