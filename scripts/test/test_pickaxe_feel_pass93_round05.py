"""Pickaxe feel pass 93 round 05: humanoidSuspended covers seat platform climb and swim (TEST ONLY)."""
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
class PickaxeFeelPass93Round05Test(unittest.TestCase):
    def test_round_05_susp_reasons(self):
        c = code(CARRY)
        h = fn(c, "local function humanoidSuspended(character): string?", "local function ridingNow")
        self.assertIn("if hum.Sit == true or hum.PlatformStand == true then", h)
        self.assertIn('return "seat"', h)
        self.assertIn("if hum.SeatPart ~= nil then", h)
        for state, reason in (("Seated","seat"), ("PlatformStanding","platform"), ("Climbing","climb"), ("Swimming","swim")):
            self.assertIn('string.find(rawState, "' + state + '", 1, true)', h)
            self.assertIn('return "' + reason + '"', h)
        # Model reasons.
        def reason(sit=False, stand=False, seat=False, state=""):
            if sit or stand or seat: return "seat"
            if "Seated" in state: return "seat"
            if "PlatformStanding" in state: return "platform"
            if "Climbing" in state: return "climb"
            if "Swimming" in state: return "swim"
            return None
        self.assertEqual(reason(sit=True), "seat")
        self.assertEqual(reason(stand=True), "seat")
        self.assertEqual(reason(seat=True), "seat")
        self.assertEqual(reason(state="Enum.HumanoidStateType.Climbing"), "climb")
        self.assertEqual(reason(state="Enum.HumanoidStateType.Swimming"), "swim")
        self.assertEqual(reason(state="Enum.HumanoidStateType.Running"), None)
        parity(self)
if __name__ == "__main__":
    unittest.main()
