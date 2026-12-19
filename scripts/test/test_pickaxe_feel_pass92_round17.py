"""Pickaxe feel pass 92 round 17: GUI hide remove and destroy stop the pool (TEST ONLY)."""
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
class PickaxeFeelPass92Round17Test(unittest.TestCase):
    def test_round_17_gui_cleanup(self):
        c = code(CLIENT)
        self.assertIn("local watchSoundGui = function() end", c)
        watch = fn(c, "watchSoundGui = function(target)", "local function soundIdNow")
        self.assertIn('target:GetPropertyChangedSignal("Enabled"):Connect', watch)
        self.assertIn("if target.Enabled ~= true then", watch)
        self.assertIn("target.Destroying:Connect", watch)
        self.assertIn("target.AncestryChanged:Connect", watch)
        self.assertIn("if not target:IsDescendantOf(game) then", watch)
        self.assertEqual(watch.count("stopHitSounds()"), 3)
        self.assertIn("watchSoundGui(gui)", c)
        build = fn(c, "local function buildJuiceGui()", "local function guiReady()")
        self.assertIn("watchSoundGui(gui)", build)
        self.assertEqual(c.count("watchSoundGui(gui)"), 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
