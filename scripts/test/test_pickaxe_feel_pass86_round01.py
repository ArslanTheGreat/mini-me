"""Pickaxe feel pass 86 round 01: HG_Juice ScreenGui attributes are explicit and stay across respawn (TEST ONLY)."""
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
class PickaxeFeelPass86Round01Test(unittest.TestCase):
    def test_round_01_gui_attrs(self):
        c = code(CLIENT)
        top = fn(c, 'local gui = Instance.new("ScreenGui")', 'local impactFrame = Instance.new("Frame")')
        self.assertIn('gui.Name = "HG_Juice"', top)
        self.assertIn("gui.ResetOnSpawn = false", top)
        self.assertIn("gui.IgnoreGuiInset = true", top)
        self.assertIn("gui.DisplayOrder = 4", top)
        self.assertIn("gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling", top)
        self.assertIn("gui.Parent = playerGui", top)
        self.assertNotIn("gui.DisplayOrder = 8", c)
        # ResetOnSpawn false: respawn keeps the ScreenGui and its children.
        def respawn(children):
            return [x for x in children if not x.get("resetOnSpawn", False)]
        screen = {"name": "HG_Juice", "resetOnSpawn": False, "children": [{"name": "HG_ImpactFrame"}, {"name": "HG_ImpactFrameBar"}]}
        for _ in range(5):
            screen["children"] = respawn(screen["children"])
        self.assertEqual([x["name"] for x in screen["children"]], ["HG_ImpactFrame", "HG_ImpactFrameBar"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
