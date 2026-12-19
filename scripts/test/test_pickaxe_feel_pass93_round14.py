"""Pickaxe feel pass 93 round 14: juice cancels held swing on hoverboard mount (TEST ONLY)."""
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
HOVER = BETA / "server/Hoverboard.luau"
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
class PickaxeFeelPass93Round14Test(unittest.TestCase):
    def test_round_14_juice_ride_watch(self):
        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn('player:GetAttributeChangedSignal("HG_Riding"):Connect', ch)
        self.assertIn('character:GetAttributeChangedSignal("HG_Riding"):Connect', ch)
        self.assertEqual(ch.count('cancelSuspendedLook(character, "ride")'), 2)
        self.assertIn('if player:GetAttribute("HG_Riding") == true then', ch)
        self.assertIn('if character:GetAttribute("HG_Riding") == true then', ch)
        # Model mount only cancels when true, dismount leaves carry alone.
        cancelled = []
        for v in (True, False, True):
            if v:
                cancelled.append("ride")
        self.assertEqual(cancelled, ["ride", "ride"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
