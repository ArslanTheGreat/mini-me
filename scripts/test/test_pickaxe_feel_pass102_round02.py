"""Pickaxe feel pass 102 round 02: swing arc and impact both honour mouse drag and clear drag memory (TEST ONLY)."""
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
class PickaxeFeelPass102Round02Test(unittest.TestCase):
    def test_round_02_drag_guards(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        sl = block(j, "local function swingSlash()", "local function impactStar")
        self.assertIn("if state.touchDragging == true then", sl)
        self.assertIn("if state.mouseDragging == true then", sl)
        self.assertLess(sl.index("if state.touchDragging == true then"), sl.index("if state.mouseDragging == true then"))
        self.assertLess(sl.index("if state.mouseDragging == true then"), sl.index("if state.swingSlashDone then"))
        w = block(j, 'character:GetAttributeChangedSignal("HG_SwingFrameNow")', 'character:GetAttributeChangedSignal("HG_ComboPhase")')
        self.assertIn("if state.mouseDragging == true then", w)
        self.assertLess(w.index("if state.touchDragging == true then"), w.index("if state.mouseDragging == true then"))
        self.assertLess(w.index("if state.mouseDragging == true then"), w.index('if character:GetAttribute("HG_ComboPhase") ~= "active" then'))
        drag_blk = w[w.index("if state.mouseDragging == true then"):w.index('if character:GetAttribute("HG_ComboPhase") ~= "active" then')]
        self.assertIn("state.lastSwingFrame = nil", drag_blk)
        self.assertIn("state.lastSwingWall = nil", drag_blk)
        self.assertNotIn("swingSlash()", drag_blk)
        imp = block(j, "local function onImpact", "local function bindTool")
        self.assertIn("if state.mouseDragging == true then", imp)
        self.assertLess(imp.index("if state.mouseDragging == true then"), imp.index("if not state.tool then"))
        self.assertNotIn("MouseButton1", imp)
        self.assertIn("keep(RunService.Heartbeat:Connect(function()", j)
        self.assertIn("updateMouseDrag()", j)
        wf = block(j, "keep(UserInputService.WindowFocusReleased:Connect(function()", "for _, child in ipairs(character:GetChildren()) do")
        self.assertIn("clearMouseMemory()", wf)
        self.assertIn("clearMouseMemory()", block(j, "local function clearLook()", "for seam, conns in pairs(seamStageConns)"))
        self.assertIn("clearMouseMemory()", block(j, "local function releaseTool()", "local toolDestroyConns"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
