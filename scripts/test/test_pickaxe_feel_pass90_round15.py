"""Pickaxe feel pass 90 round 15: drop respawn rejoin reset clear seam state (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
PICK = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "client/Tools.luau"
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
class Pass90Round15(unittest.TestCase):
    def test_round_15(self):
        c = code(CLIENT)
        self.assertIn('local function swingStageNow', c)
        self.assertIn('[Juice] feel pass 90 ready:', raw(CLIENT))
        rel = fn(c, 'local function releaseTool()', 'local toolDestroyConns')
        self.assertIn('clearLook()', rel)
        died = fn(c, 'humanoid.Died:Connect(function()', 'character.ChildAdded:Connect(function(child)')
        self.assertIn('releaseTool()', died)
        self.assertIn('clearLook()', died)
        added = fn(c, 'player.CharacterAdded:Connect(function(character)', 'Players.PlayerRemoving:Connect(function(leaving)')
        self.assertIn('releaseTool()', added)
        self.assertIn('clearLook()', added)
        leaving = fn(c, 'Players.PlayerRemoving:Connect(function(leaving)', '[Juice] ready:')
        self.assertIn('releaseTool()', leaving)
        self.assertIn('clearLook()', leaving)
        reset = fn(c, 'character:GetAttributeChangedSignal("HG_PickSwingReset"):Connect(function()', 'character:GetAttributeChangedSignal("HG_SwingFrameNow")')
        self.assertIn('clearLook()', reset)
        drop = fn(c, 'local function watchDestroy(tool)', 'local function watchCharacter(')
        self.assertIn('releaseTool()', drop)
        self.assertNotIn('SetAttribute', c)
if __name__ == "__main__":
    unittest.main()
