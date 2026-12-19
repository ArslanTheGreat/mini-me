"""Pickaxe feel pass 97 round 09: phone tool button uses server Equip and no client swing (TEST ONLY)."""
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
class PickaxeFeelPass97Round09Test(unittest.TestCase):
    def test_round_09_phone_button(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_97", ct)
        self.assertIn("FEEL_PASS_97", jt)
        hh = txt(HUD)
        self.assertIn('remotes:FindFirstChild("Equip")', hh)
        self.assertIn("equipFn:InvokeServer(id)", hh)
        self.assertNotIn("PickaxeSwing", hh)
        self.assertNotIn("HG_Swing", hh)
        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertNotIn("PickaxeSwing", a)
        self.assertNotIn("HG_Swing", a)
        parity(self)
if __name__ == "__main__":
    unittest.main()
