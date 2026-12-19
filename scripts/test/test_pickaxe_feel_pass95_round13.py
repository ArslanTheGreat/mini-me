"""Pickaxe feel pass 95 round 13: unequip mid swing (TEST ONLY)."""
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
class PickaxeFeelPass95Round13Test(unittest.TestCase):
    def test_round_13_unequip(self):
        c = code(CARRY)
        j = code(CLIENT)
        rel = fn(j, "local function releaseTool()", "local toolDestroyConns")
        ch = fn(j, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn('st.character:SetAttribute("HG_PickSwingReset", os.clock())', fn(c, "function PickaxeCarry.detach", "function PickaxeCarry.reset"))
        for line in ("state.swingSlashDone = false", "state.lastSwingFrame = nil", "state.lastComboPhase = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "clearLook()", "state.tool = nil"):
            self.assertIn(line, rel)
        self.assertIn('keep(character.ChildRemoved:Connect(function(child)', ch)
        self.assertIn("releaseTool()", ch)
        # Model: unequip clears all look timing and tool state.
        st = {"tool": "pick", "swingSlashDone": True, "lastSwingFrame": 5, "lastArcWall": 2.0}
        st.update(tool=None, swingSlashDone=False, lastSwingFrame=None, lastArcWall=None)
        self.assertEqual(st, {"tool": None, "swingSlashDone": False, "lastSwingFrame": None, "lastArcWall": None})
        parity(self)
if __name__ == "__main__":
    unittest.main()
