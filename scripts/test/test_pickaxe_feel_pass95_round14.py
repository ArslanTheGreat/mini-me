"""Pickaxe feel pass 95 round 14: rapid clicks pattern finding (TEST ONLY)."""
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
class PickaxeFeelPass95Round14Test(unittest.TestCase):
    def test_round_14_rapid_pattern(self):
        c = code(CARRY)
        j = code(CLIENT)
        mine = code(MINE)
        clip = code(CLIP)
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        # Read-only finding: MineLifeClient is outside this lane and keeps one hit per click by ignoring extra taps in cooldown or during a swing.
        self.assertIn("if now < nextSwingAt then", mine)
        self.assertIn("local action, stage = PickaxeClip.patternTap(pattern)", mine)
        self.assertIn("tap during swing stage", mine)
        self.assertIn("if state.activeStage ~= 0 then", clip)
        self.assertIn("PATTERN_COUNT", clip)
        # Lane side: fresh rapid frames and active phases clear done so each click can show its own arc.
        frame = fn(j, "keep(character:GetAttributeChangedSignal(\"HG_SwingFrameNow\"):Connect(function()", "keep(character:GetAttributeChangedSignal(\"HG_ComboPhase\"):Connect(function()")
        self.assertIn("state.swingSlashDone = false", frame)
        self.assertLess(frame.index("state.swingSlashDone = false"), frame.index("state.lastArcWall = nil"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
