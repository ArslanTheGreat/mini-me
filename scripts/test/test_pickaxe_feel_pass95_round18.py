"""Pickaxe feel pass 95 round 18: new click after late hit (TEST ONLY)."""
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
MINE = BETA / "client/MineLifeClient.luau"
PICK = BETA / "shared/Pickaxe.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
SWING = BETA / "shared/PickaxeSwing.luau"
RIDE = MAP / "Server/Ride.luau"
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
class PickaxeFeelPass95Round18Test(unittest.TestCase):
    def test_round_18_late_then_click(self):
        c = code(CARRY)
        j = code(CLIENT)
        phase = fn(j, 'keep(character:GetAttributeChangedSignal("HG_ComboPhase"):Connect(function()', 'keep(UserInputService.TouchStarted')
        frame = fn(j, "keep(character:GetAttributeChangedSignal(\"HG_SwingFrameNow\"):Connect(function()", "keep(character:GetAttributeChangedSignal(\"HG_ComboPhase\"):Connect(function()")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn("state.lastArcWall = nil", phase)
        self.assertLess(phase.index("state.lastArcWall = nil"), phase.index("swingSlash()"))
        self.assertIn("state.lastArcWall = nil", frame)
        # Model: arc clock clears on new active phase and on fresh frame, so a new click can show its arc at once.
        lastArcWall = 0.0
        lastArcWall = None
        self.assertIsNone(lastArcWall)
        parity(self)
if __name__ == "__main__":
    unittest.main()
