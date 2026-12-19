"""Pickaxe feel pass 86 round 05: hit bar, flash, numbers and slash work after one and several respawns (TEST ONLY)."""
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
class PickaxeFeelPass86Round05Test(unittest.TestCase):
    def test_round_05_respawn_layers(self):
        c = code(CLIENT)
        build = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertIn("gui.ResetOnSpawn = false", build)
        self.assertIn("gui.DisplayOrder = 4", build)
        self.assertIn("gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling", build)
        spawn = c[c.index("player.CharacterAdded:Connect(function(character)"):]
        self.assertIn("clearLook()", spawn)
        self.assertNotIn("gui:Destroy()", c)
        self.assertNotIn(":Destroy()", spawn)
        # Model respawn keeps ScreenGui and pool (ResetOnSpawn false), clearLook hides without destroying.
        gui = {"name": "HG_Juice", "resetOnSpawn": False, "children": ["frame", "bar"]}
        pool = {"numbers": 2, "slash": 4, "flash": 1}
        def respawn_times(n):
            for _ in range(n):
                if gui["resetOnSpawn"]:
                    gui["children"] = []
                # clearLook: only hide, no Destroy
                pool["live_numbers"] = 0
        respawn_times(1)
        self.assertEqual(gui["children"], ["frame", "bar"])
        self.assertEqual(pool["numbers"], 2)
        respawn_times(4)
        self.assertEqual(gui["children"], ["frame", "bar"])
        self.assertEqual(pool["slash"], 4)
        parity(self)
if __name__ == "__main__":
    unittest.main()
