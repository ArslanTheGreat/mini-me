"""Pickaxe feel pass 97 round 15: fresh equip never starts a swing by itself in carry or juice (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
PICKCLIENT = BETA / "client/PickaxeClient.luau"
MINECLIENT = BETA / "client/MineLifeClient.luau"
HUD = BETA / "client/HudButtons.luau"
TOOLOWN = BETA / "server/ToolOwn.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
class PickaxeFeelPass97Round15Test(unittest.TestCase):
    def test_round_15_no_self_start(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_97", ct)
        self.assertIn("FEEL_PASS_97", jt)
        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertNotIn("swingSlash", a)
        self.assertNotIn("HG_SwingFrameNow", a)
        bt = nblock(j, "local function bindTool")
        self.assertNotIn("swingSlash()", bt)
        self.assertNotIn("showBanner", bt)
        mc = txt(MINECLIENT)
        self.assertIn('asTool.Equipped:Connect(function()', mc)
        self.assertIn("PickaxeClip.patternReset(pattern)", mc)
        self.assertIn('publishPattern(0, "idle", false)', mc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
