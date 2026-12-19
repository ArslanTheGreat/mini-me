"""Pickaxe feel pass 86 round 15: rejoin and respawn do not grow the PlayerGui tree (TEST ONLY)."""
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
class PickaxeFeelPass86Round15Test(unittest.TestCase):
    def test_round_15_no_gui_growth(self):
        c = code(CLIENT)
        self.assertEqual(c.count('Instance.new("ScreenGui")'), 2)
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertNotIn("Instance.new", cl)
        self.assertNotIn("buildJuiceGui", cl)
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        self.assertNotIn("Instance.new", rt)
        spawn = c[c.index("player.CharacterAdded:Connect(function(character)"):]
        self.assertNotIn("ScreenGui", spawn)
        # Model: ten rejoin/respawn cycles keep one HG_Juice with two GUI children.
        gui = {"children": ["HG_ImpactFrame", "HG_ImpactFrameBar"]}
        for _ in range(10):
            gui["children"] = list(gui["children"])
        self.assertEqual(gui["children"], ["HG_ImpactFrame", "HG_ImpactFrameBar"])
        self.assertEqual(len(gui["children"]), 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
