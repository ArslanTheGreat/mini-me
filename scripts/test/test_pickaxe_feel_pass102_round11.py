"""Pickaxe feel pass 102 round 11: juice impact drops old tool, bumps tier epoch and clears arc clock on swap (TEST ONLY)."""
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
class PickaxeFeelPass102Round11Test(unittest.TestCase):
    def test_round_11_impact_swap(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        imp = block(j, "local function onImpact", "local function bindTool")
        first = block(imp, "if state.tool.Parent ~= character then", "local equippedKey = syncTierNow()")
        self.assertIn("state.tool = nil", first)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", first)
        self.assertIn("state.impactTier = nil", first)
        self.assertIn("state.lastArcWall = nil", first)
        self.assertIn("clearLook()", first)
        self.assertIn("return", first)
        self.assertIn("local equippedKey = syncTierNow()", imp)
        second = block(imp, "local equippedKey = syncTierNow()", "local hitFrame = swingFrameNow(character)")
        self.assertIn('if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= character then', second)
        self.assertIn("state.tool = nil", second)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", second)
        self.assertIn("state.impactTier = nil", second)
        self.assertIn("state.lastArcWall = nil", second)
        self.assertIn("clearLook()", second)
        self.assertLess(second.index("clearLook()"), imp.index("local hitFrame = swingFrameNow(character)"))
        self.assertEqual(imp.count("state.tierEpoch = (state.tierEpoch or 0) + 1"), 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
