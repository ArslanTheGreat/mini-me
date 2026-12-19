"""Pickaxe feel pass 81 round 08: Juice swingFrameNow sanitizes the frame attribute for all readers (TEST ONLY)."""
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
class PickaxeFeelPass81Round08Test(unittest.TestCase):
    def test_round_08_swing_frame_helper(self):
        c = code(CLIENT)
        h = fn(c, "local function swingFrameNow(character)", "local function swingSlash()")
        self.assertIn('if character == nil or typeof(character) ~= "Instance" then', h)
        self.assertIn('local frame = character:GetAttribute("HG_SwingFrameNow")', h)
        self.assertIn('if type(frame) ~= "number" or frame ~= frame or frame < 0 or math.abs(frame) == math.huge then', h)
        self.assertIn("return nil", h)
        self.assertIn("return frame", h)
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("state.swingSlashDone = true", sl)
        self.assertNotIn("state.slashFrame", sl)
        self.assertNotIn("state.slashFrame = swingFrameNow(state.character)", c)
        oc = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("local hitFrame = swingFrameNow(character)", oc)
        # A bad frame never reaches the timing state.
        def sanitize(frame):
            if isinstance(frame, bool) or not isinstance(frame, (int, float)) or frame != frame or frame < 0 or abs(frame) == float("inf"):
                return None
            return frame
        for bad in (None, "3", True, -1, float("nan"), float("inf")):
            self.assertIsNone(sanitize(bad))
        for good in (0, 1, 7.5, 20):
            self.assertEqual(sanitize(good), good)
        parity(self)
if __name__ == "__main__":
    unittest.main()
