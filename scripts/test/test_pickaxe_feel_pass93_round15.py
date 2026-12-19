"""Pickaxe feel pass 93 round 15: cancelSuspendedLook clears swing memory and look only (TEST ONLY)."""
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
HOVER = BETA / "server/Hoverboard.luau"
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
class PickaxeFeelPass93Round15Test(unittest.TestCase):
    def test_round_15_cancel_look(self):
        c = code(CLIENT)
        f = fn(c, "local function cancelSuspendedLook(character, reason: string)", "local function watchCharacter")
        self.assertIn("state.swingSlashDone = false", f)
        self.assertIn("state.lastComboPhase = nil", f)
        self.assertIn("state.lastSwingFrame = nil", f)
        self.assertIn("state.lastSwingWall = nil", f)
        self.assertIn("clearTouchMemory()", f)
        self.assertIn("clearLook()", f)
        self.assertIn('print("[Juice] feel pass 93: "', f)
        self.assertNotIn("SetAttribute", f)
        self.assertNotIn("SetAttribute", c)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', code(CARRY))
        parity(self)
if __name__ == "__main__":
    unittest.main()
