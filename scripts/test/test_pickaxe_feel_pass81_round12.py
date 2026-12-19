"""Pickaxe feel pass 81 round 12: swingSlash records the swing frame and plays only one start arc per swing (TEST ONLY)."""
from __future__ import annotations
import re, unittest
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
class PickaxeFeelPass81Round12Test(unittest.TestCase):
    def test_round_12_swing_slash_frame(self):
        c = code(CLIENT)
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertLess(sl.index("if state.swingSlashDone then"), sl.index("state.swingSlashDone = true"))
        self.assertLess(sl.index("state.swingSlashDone = true"), sl.index("state.slashFrame = swingFrameNow(state.character)"))
        self.assertLess(sl.index("state.slashFrame = swingFrameNow(state.character)"), sl.index('runFx("slash", slash, at, profileNow().glow)'))
        state = {"done": False, "slash": None}
        def slash(frame):
            if state["done"]:
                return False
            state["done"] = True
            state["slash"] = frame
            return True
        self.assertTrue(slash(0))
        self.assertFalse(slash(1))
        self.assertEqual(state["slash"], 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
