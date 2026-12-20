"""Pickaxe feel pass 102 round 01: mouse drag helper tracks held button with no second input path (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
class PickaxeFeelPass102Round01Test(unittest.TestCase):
    def test_round_01_drag_helper(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        for line in ("mouseHeld = false,", "mouseDragDistance = 0,", "mouseDragging = false,"):
            self.assertIn(line, j)
        cl = nblock(j, "local function clearMouseMemory()")
        for line in ("state.mouseHeld = false", "state.mouseDragDistance = 0", "state.mouseDragging = false"):
            self.assertIn(line, cl)
        md = nblock(j, "local function updateMouseDrag()")
        self.assertIn("UserInputService:IsMouseButtonPressed(Enum.UserInputType.MouseButton1) == true", md)
        self.assertIn("UserInputService:GetMouseDelta()", md)
        self.assertIn("delta.Magnitude", md)
        self.assertIn("(tonumber(state.mouseDragDistance) or 0) > TOUCH_DRAG_SLOP", md)
        self.assertIn("state.mouseDragging = true", md)
        self.assertIn("state.lastSwingFrame = nil", md)
        self.assertIn("state.lastSwingWall = nil", md)
        self.assertIn("state.mouseDragging = false", md)
        for bad in ("InputBegan", "InputChanged", "InputEnded", "ContextActionService", "BindAction", "Tool.Activated"):
            self.assertNotIn(bad, md)
        self.assertEqual(j.count("SetAttribute"), 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
