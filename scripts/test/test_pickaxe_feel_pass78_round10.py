"""Pickaxe feel pass 78 round 10: a new swing frame resets swing-start slash for rapid clicks (TEST ONLY)."""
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
class PickaxeFeelPass78Round10Test(unittest.TestCase):
    def test_round_10_swing_frame_resets(self):
        cl = code(CLIENT)
        w = fn(cl, "local function watchCharacter", "local remotes = ReplicatedStorage")
        self.assertIn('keep(character:GetAttributeChangedSignal("HG_SwingFrameNow"):Connect(function()', w)
        blk = w[w.index('keep(character:GetAttributeChangedSignal("HG_SwingFrameNow"):Connect(function()'):w.index('keep(character:GetAttributeChangedSignal("HG_ComboPhase"):Connect(function()')]
        self.assertIn('local frame = character:GetAttribute("HG_SwingFrameNow")', blk)
        self.assertIn("local last = state.lastSwingFrame", blk)
        self.assertIn('if frame == 0 or (type(last) == "number" and frame < last) then', blk)
        self.assertIn("state.swingSlashDone = false", blk)
        self.assertIn("state.lastSwingFrame = frame", blk)
        # Frames 0,1,2 then a fresh 0: only frame 0 or a lower frame allows another swing slash.
        done = True
        last = None
        resets = 0
        for frame in (0, 1, 2, 0, 1):
            if frame == 0 or (isinstance(last, (int, float)) and frame < last):
                done = False; resets += 1
            last = frame
        self.assertEqual(resets, 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
