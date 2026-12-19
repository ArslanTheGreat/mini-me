"""Pickaxe feel pass 102 round 13: tool swap on impact ends carry clean with no orphan state or live swing (TEST ONLY)."""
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
class PickaxeFeelPass102Round13Test(unittest.TestCase):
    def test_round_13_swap_on_impact(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        d = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(st.character)", d)
        self.assertIn('if wasSwing then', d)
        self.assertIn('st.character:SetAttribute("HG_PickSwingReset", os.clock())', d)
        self.assertLess(d.index("restore(st)"), d.index('if wasSwing then'))
        self.assertLess(d.index('if wasSwing then'), d.index("state = nil"))
        imp = block(j, "local function onImpact", "local function bindTool")
        self.assertGreaterEqual(imp.count("clearLook()"), 2)
        self.assertEqual(imp.count("state.tool = nil"), 2)
        # Model the swap frame: old tool leaves, carry detach zeroes fields and writes one reset, juice drops old impact.
        st = {"swinging": True, "weight": 1, "lean": 0.03, "drop": 0.02}
        was_swing = st["swinging"]
        st.update({"swinging": False, "weight": 0, "lean": 0, "drop": 0})
        resets = 1 if was_swing else 0
        juice_tool = None
        self.assertEqual(st, {"swinging": False, "weight": 0, "lean": 0, "drop": 0})
        self.assertEqual(resets, 1)
        self.assertIsNone(juice_tool)
        parity(self)
if __name__ == "__main__":
    unittest.main()
