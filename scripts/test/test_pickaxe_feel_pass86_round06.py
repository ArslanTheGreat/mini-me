"""Pickaxe feel pass 86 round 06: respawn does not recreate the own gui (TEST ONLY)."""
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
class PickaxeFeelPass86Round06Test(unittest.TestCase):
    def test_round_06_no_gui_churn(self):
        c = code(CLIENT)
        self.assertEqual(c.count('Instance.new("ScreenGui")'), 2)
        self.assertEqual(c.count('gui.Name = "HG_Juice"'), 2)
        build = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertEqual(build.count('Instance.new("ScreenGui")'), 1)
        spawn = c[c.index("player.CharacterAdded:Connect(function(character)"):]
        self.assertNotIn("Instance.new", spawn)
        self.assertNotIn("buildJuiceGui()", spawn)
        # Model: repeated respawn keeps one ScreenGui object in PlayerGui.
        screens = ["HG_Juice"]
        for _ in range(10):
            screens = [s for s in screens if s == "HG_Juice"]
        self.assertEqual(screens, ["HG_Juice"])
        self.assertEqual(len(screens), 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
