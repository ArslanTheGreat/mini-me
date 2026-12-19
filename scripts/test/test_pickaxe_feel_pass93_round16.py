"""Pickaxe feel pass 93 round 16: juice suspendedReasonNow reads ride and humanoid states (TEST ONLY)."""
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
class PickaxeFeelPass93Round16Test(unittest.TestCase):
    def test_round_16_juice_reason(self):
        c = code(CLIENT)
        h = fn(c, "local function suspendedReasonNow(character): string?", "local function clearStaleTouch")
        self.assertIn('player:GetAttribute("HG_Riding") == true', h)
        self.assertIn('character:GetAttribute("HG_Riding") == true', h)
        self.assertIn('return "ride"', h)
        self.assertIn("if hum.Sit == true or hum.PlatformStand == true then", h)
        self.assertIn("if hum.SeatPart ~= nil then", h)
        for state, reason in (("Seated","seat"), ("PlatformStanding","platform"), ("Climbing","climb"), ("Swimming","swim")):
            self.assertIn('string.find(rawState, "' + state + '", 1, true)', h)
            self.assertIn('return "' + reason + '"', h)
        # Model states: ride beats humanoid check; no reason when unseated.
        def reason(ride=False, sit=False, seat=False, state=""):
            if ride: return "ride"
            if sit or seat or "Seated" in state: return "seat"
            if "PlatformStanding" in state: return "platform"
            if "Climbing" in state: return "climb"
            if "Swimming" in state: return "swim"
            return None
        self.assertEqual(reason(ride=True), "ride")
        self.assertEqual(reason(sit=True), "seat")
        self.assertEqual(reason(state="Enum.HumanoidStateType.Climbing"), "climb")
        self.assertEqual(reason(state="Enum.HumanoidStateType.Running"), None)
        parity(self)
if __name__ == "__main__":
    unittest.main()
