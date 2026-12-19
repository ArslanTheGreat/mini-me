"""Pickaxe feel pass 77 round 06: rapid click frame wins over a stale done flag (TEST ONLY)."""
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
class PickaxeFeelPass77Round06Test(unittest.TestCase):
    def test_round_06_frame_wins_done(self):
        f = fn(code(CARRY), "function PickaxeCarry.isSwinging", "function PickaxeCarry.targetFor")
        self.assertIn('if character:GetAttribute("HG_SwingDone") == true then', f)
        d = f[f.index('if character:GetAttribute("HG_SwingDone") == true then'):f.index("if type(PickaxeCarry.SWING_FRAME_ATTR)")]
        self.assertIn('local frameNow = character:GetAttribute("HG_SwingFrameNow")', d)
        self.assertIn('type(frameNow) == "number" and frameNow == frameNow and frameNow >= 0 and frameNow ~= math.huge and frameNow ~= -math.huge', d)
        self.assertLess(f.index("HG_SwingDone"), f.index("SWING_FRAME_ATTR"))
        def swinging(done, frame):
            if done:
                ok = isinstance(frame, (int, float)) and frame == frame and frame >= 0 and abs(frame) != math.inf
                if not ok:
                    return False
            return isinstance(frame, (int, float)) and frame >= 0
        self.assertTrue(swinging(True, 0))
        self.assertFalse(swinging(True, None))
        parity(self)
if __name__ == "__main__":
    unittest.main()
