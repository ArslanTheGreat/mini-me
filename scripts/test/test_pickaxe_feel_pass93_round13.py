"""Pickaxe feel pass 93 round 13: juice cancels held swing on humanoid state changes (TEST ONLY)."""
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
class PickaxeFeelPass93Round13Test(unittest.TestCase):
    def test_round_13_juice_state_watch(self):
        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn("humanoid.StateChanged:Connect", ch)
        for state, reason in (("Seated","seat"), ("PlatformStanding","platform"), ("Climbing","climb"), ("Swimming","swim")):
            self.assertIn('string.find(rawState, "' + state + '", 1, true)', ch)
            self.assertIn('cancelSuspendedLook(character, "' + reason + '")', ch)
        self.assertIn('humanoid:GetPropertyChangedSignal("SeatPart"):Connect', ch)
        self.assertIn('humanoid:GetPropertyChangedSignal("Sit"):Connect', ch)
        self.assertIn('humanoid:GetPropertyChangedSignal("PlatformStand"):Connect', ch)
        self.assertIn("if humanoid.SeatPart ~= nil then", ch)
        self.assertIn("if humanoid.Sit == true then", ch)
        self.assertIn("if humanoid.PlatformStand == true then", ch)
        parity(self)
if __name__ == "__main__":
    unittest.main()
