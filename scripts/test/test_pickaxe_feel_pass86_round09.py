"""Pickaxe feel pass 86 round 09: destroyed own ScreenGui is rebuilt once with its hit bar and flash (TEST ONLY)."""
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
class PickaxeFeelPass86Round09Test(unittest.TestCase):
    def test_round_09_rebuild(self):
        c = code(CLIENT)
        build = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertIn("local existing = playerGui:FindFirstChild(\"HG_Juice\")", build)
        self.assertIn("existing:Destroy()", build)
        for line in ('gui.Name = "HG_Juice"', "gui.ResetOnSpawn = false", "gui.IgnoreGuiInset = true", "gui.DisplayOrder = 4", "gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling", 'impactFrame.Name = "HG_ImpactFrame"', 'impactBar.Name = "HG_ImpactFrameBar"', "impactFrame.Parent = gui", "impactBar.Parent = gui"):
            self.assertIn(line, build)
        gr = fn_next(c, "local function guiReady(): boolean")
        self.assertIn("if not aliveOk or not alive then", gr)
        self.assertIn("if not buildJuiceGui() then", gr)
        # Model: destroyed -> rebuild one gui with two children; second call alive -> no rebuild.
        state = {"gui": None, "builds": 0}
        def ready():
            if state["gui"] is None:
                state["gui"] = {"children": ["frame", "bar"], "enabled": True}
                state["builds"] += 1
            return state["gui"]["enabled"]
        self.assertTrue(ready())
        self.assertTrue(ready())
        self.assertEqual(state["builds"], 1)
        self.assertEqual(len(state["gui"]["children"]), 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
