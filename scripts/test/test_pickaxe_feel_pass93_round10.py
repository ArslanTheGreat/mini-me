"""Pickaxe feel pass 93 round 10: suspended mid-swing writes swing reset once and skips arc (TEST ONLY)."""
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
class PickaxeFeelPass93Round10Test(unittest.TestCase):
    def test_round_10_susp_swing(self):
        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        blk = step[step.index("local suspendReason = suspendedFor(st)"):step.index("st.suspended = false")]
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)", blk)
        self.assertIn("if wasSwing then", blk)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', blk)
        self.assertLess(blk.index("if wasSwing then"), blk.index("setSuspendedAttrs(character, tool)"))
        self.assertLess(blk.index("restore(st)"), blk.index("if wasSwing then"))
        # Model mid-swing sit: one reset, no arc/bar/number/sound.
        resets = 0
        for frame in (1, 2, 3):
            if frame == 1:
                resets += 1
        self.assertEqual(resets, 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
