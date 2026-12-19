"""Pickaxe feel pass 96 round 07: carry attach reports the swapped tier key before any step (TEST ONLY)."""
from __future__ import annotations
import math, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
PHYS = BETA / "server/PhysicalMining.luau"
MINE = BETA / "server/MiningService.luau"
HUD = MAP / "Client/HUD.luau"
SAVE = BETA / "server/Save.luau"
MOTION = BETA / "client/WorldMotionClient.luau"
MINE_CLIENT = BETA / "client/MineLifeClient.luau"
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
class PickaxeFeelPass96Round07Test(unittest.TestCase):
    def test_round_07_attach_tier(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_96", ct)
        self.assertIn("FEEL_PASS_96", jt)
        a = block(c, "st.suspended = ridingNow(character)", "ensureBound()")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))', a)
        self.assertLess(a.index('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))'), a.index("if st.suspended then"))
        tail = a[a.index('HG_PickCarryTier'):a.index('HG_PickCarryTier') + 120]
        self.assertNotIn('or "wood"', tail)
        parity(self)
if __name__ == "__main__":
    unittest.main()
