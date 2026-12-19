"""Pickaxe feel pass 100 round 04: carry thirdBeatActive reads stage three with active phase or swing (TEST ONLY)."""
from __future__ import annotations
import hashlib, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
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
class PickaxeFeelPass100Round04Test(unittest.TestCase):
    def test_round_04_third_helper(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_100", ct)
        self.assertIn("FEEL_PASS_100", jt)
        h = block(c, "local function thirdBeatActive(character)", "local function noteTierChange")
        self.assertIn('character:GetAttribute("HG_ComboStage") or character:GetAttribute("HG_SwingStage")', h)
        self.assertIn("local n = tonumber(stage)", h)
        self.assertIn("PickaxeCarry.COMBO_PHASE_ATTR", h)
        self.assertIn("PickaxeCarry.isSwinging(character)", h)
        self.assertIn("math.floor(n) == 3", h)
        self.assertIn("return active and n ~= nil and math.floor(n) == 3", h)
        parity(self)
if __name__ == "__main__":
    unittest.main()
