"""Pickaxe feel pass 84 round 09: unequip, tier swap, respawn, teleport and cancel all reach the number cleanup (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
def server_points(pick, hits_before):
    p = int(pick)
    h = int(hits_before)
    points = 1
    if p >= 3:
        points = 2
    progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
    h += progression
    if p >= 2 and h % 3 == 0:
        h += 1
        points = 2
    if p >= 2 and h % 2 == 0:
        h += 1
        points = 2
    return points
class PickaxeFeelPass84Round09Test(unittest.TestCase):
    def test_round_09_lifecycle_cleanup(self):
        c = code(CLIENT)
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        self.assertIn("clearLook()", rt)
        self.assertLess(rt.index("state.impactToken += 1"), rt.index("clearLook()"))
        wd = fn(c, "local function watchDestroy(tool)", "local function watchCharacter")
        self.assertIn("releaseTool()", wd)
        wc = fn(c, "local function watchCharacter(character)", "if humanoid then")
        self.assertIn("state.touchWall = nil", wc)
        self.assertLess(wc.index("state.lastSwingFrame = nil"), wc.index("state.touchWall = nil"))
        anc = fn(c, "keep(character.AncestryChanged:Connect(function()", "keep(character:GetAttributeChangedSignal(\"HG_PickSwingReset\")")
        self.assertIn("clearLook()", anc)
        reset = fn(c, "keep(character:GetAttributeChangedSignal(\"HG_PickSwingReset\"):Connect(function()", "keep(character:GetAttributeChangedSignal(\"HG_SwingFrameNow\")")
        self.assertIn("clearLook()", reset)
        bt = fn(c, "local function bindTool(tool)", "local function releaseTool()")
        self.assertIn("clearLook()", bt)
        spawn = c[c.index("player.CharacterAdded:Connect(function(character)"):]
        self.assertIn("clearLook()", spawn)
        self.assertIn("clearNumberPool()", fn(c, "local function clearLook()", "local function pickNow()"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
