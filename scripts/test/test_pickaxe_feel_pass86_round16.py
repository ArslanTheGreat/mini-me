"""Pickaxe feel pass 86 round 16: own layer names, parenting and tint stay as designed (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass86Round16Test(unittest.TestCase):
    def test_round_16_layer_objects(self):
        c = code(CLIENT)
        top = c[c.index('local gui = Instance.new("ScreenGui")'):c.index("local impactBase = {")]
        self.assertIn('gui.Name = "HG_Juice"', top)
        self.assertIn('impactFrame.Name = "HG_ImpactFrame"', top)
        self.assertIn('impactBar.Name = "HG_ImpactFrameBar"', top)
        self.assertIn('impactTint.Name = "HG_ImpactFrameTint"', top)
        self.assertIn("impactFrame.Parent = gui", top)
        self.assertIn("impactBar.Parent = gui", top)
        self.assertIn("impactTint.Parent = Lighting", top)
        self.assertNotIn("impactTint.Parent = gui", c)
        build = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertIn('impactFrame.Name = "HG_ImpactFrame"', build)
        self.assertIn('impactBar.Name = "HG_ImpactFrameBar"', build)
        self.assertNotIn("impactTint", build)
        parity(self)
if __name__ == "__main__":
    unittest.main()
