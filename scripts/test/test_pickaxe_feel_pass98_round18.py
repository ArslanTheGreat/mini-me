"""Pickaxe feel pass 98 round 18: lower tier swap clears old arc and report lists 37 parity files and commits (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
DOC = ROOT / "docs/PICKAXE-FEEL-PASS98.md"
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
class PickaxeFeelPass98Round18Test(unittest.TestCase):
    def test_round_18_lower_report(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_98", ct)
        self.assertIn("FEEL_PASS_98", jt)
        a = nblock(j, "local function applyTierNow")
        self.assertIn("state.lastArcWall = nil", a)
        self.assertIn("clearLook()", a)
        self.assertIn("higher and lower tier swaps while held", jt)
        self.assertIn("Every file whose BETA and map copies now differ (37)", doc)
        self.assertIn("cd93ddcee", doc)
        self.assertIn("8f0f137a2", doc)
        self.assertIn("Already differed before `1c84d455c`", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
