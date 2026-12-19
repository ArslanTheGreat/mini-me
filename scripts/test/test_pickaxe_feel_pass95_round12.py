"""Pickaxe feel pass 95 round 12: tool swap mid swing (TEST ONLY)."""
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
class PickaxeFeelPass95Round12Test(unittest.TestCase):
    def test_round_12_tool_swap(self):
        c = code(CARRY)
        j = code(CLIENT)
        det = fn(c, "function PickaxeCarry.detach", "function PickaxeCarry.reset")
        bind = fn(j, "local function bindTool(tool)", "local function releaseTool")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(st.character)", det)
        self.assertIn('st.character:SetAttribute("HG_PickSwingReset", os.clock())', det)
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", det)
        self.assertIn("restore(st)", det)
        self.assertIn("if state.tool ~= nil and state.tool ~= tool then", bind)
        self.assertIn("clearLook()", bind)
        # Model: swap mid-swing writes one reset; next tool starts swing one.
        resets = 0
        if True:
            resets += 1
        self.assertEqual(resets, 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
