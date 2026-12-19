"""Pickaxe feel pass 78 round 12: a removed character clears hit juice at once (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass78Round12Test(unittest.TestCase):
    def test_round_12_ancestry_cleanup(self):
        w = fn(code(CLIENT), "local function watchCharacter", "local remotes = ReplicatedStorage")
        self.assertIn("keep(character.AncestryChanged:Connect(function()", w)
        blk = w[w.index("keep(character.AncestryChanged:Connect(function()"):w.index('keep(character:GetAttributeChangedSignal("HG_SwingFrameNow")')]
        self.assertIn("if not character:IsDescendantOf(game) then", blk)
        self.assertIn("releaseTool()", blk)
        self.assertIn("state.character = nil", blk)
        self.assertIn("clearLook()", blk)
        self.assertIn("disconnectAll()", blk)
        self.assertLess(blk.index("releaseTool()"), blk.index("disconnectAll()"))
        self.assertGreater(w.index("character.AncestryChanged"), w.index("character.ChildRemoved:Connect"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
