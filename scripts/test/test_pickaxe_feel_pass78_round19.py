"""Pickaxe feel pass 78 round 19: swing start slash still one per swing (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass78Round19Test(unittest.TestCase):
    def test_round_19_swing_slash_once(self):
        cl = code(CLIENT)
        sl = fn(cl, "local function swingSlash()", "local function impactStar")
        self.assertIn("if state.swingSlashDone then", sl)
        self.assertIn("return", sl)
        self.assertIn("state.swingSlashDone = true", sl)
        self.assertLess(sl.index("if state.swingSlashDone then"), sl.index("state.swingSlashDone = true"))
        w = fn(cl, "local function watchCharacter", "local remotes = ReplicatedStorage")
        self.assertIn('if state.lastComboPhase ~= "active" then', w)
        self.assertIn("swingSlash()", w)
        # Done flag blocks a second slash until a new frame or a phase reset clears it.
        done = False
        calls = 0
        def swing():
            nonlocal done, calls
            if done:
                return
            done = True; calls += 1
        swing(); swing()
        self.assertEqual(calls, 1)
        done = False
        swing()
        self.assertEqual(calls, 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
