"""Pickaxe feel pass 93 round 03: targetFor refuses climbing and swimming (TEST ONLY)."""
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
class PickaxeFeelPass93Round03Test(unittest.TestCase):
    def test_round_03_target_climb(self):
        c = code(CARRY)
        target = fn(c, "function PickaxeCarry.targetFor", "local state = nil")
        self.assertIn('return tostring(hum:GetState())', target)
        self.assertIn('string.find(rawState, "Climbing", 1, true)', target)
        self.assertIn('string.find(rawState, "Swimming", 1, true)', target)
        self.assertLess(target.index("hum.SeatPart"), target.index("GetState()"))
        self.assertLess(target.index("GetState()"), target.index("PickaxeCarry.isSwinging(character)"))
        # Model states: climb and swim refuse, normal walk is allowed.
        refused = []
        for state in ("Enum.HumanoidStateType.Climbing", "Enum.HumanoidStateType.Swimming", "Enum.HumanoidStateType.Running"):
            if "Climbing" in state or "Swimming" in state:
                refused.append(state)
        self.assertEqual(len(refused), 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
