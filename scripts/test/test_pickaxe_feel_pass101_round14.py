"""Pickaxe feel pass 101 round 14: zone teleport writes one swing reset and keeps the held tier through step (TEST ONLY)."""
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
class PickaxeFeelPass101Round14Test(unittest.TestCase):
    def test_round_14_zone_reset(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_101", ct)
        self.assertIn("FEEL_PASS_101", jt)
        t = block(c, "if isFiniteNumber(jumpDist) and jumpDist > teleportDist", "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist")
        self.assertEqual(t.count('character:SetAttribute("HG_PickSwingReset"'), 1)
        self.assertIn("st.wasSwinging = false", t)
        self.assertIn("st.returnHold = 0", t)
        s = nblock(c, "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))', s)
        self.assertIn("local target = if st.swapAbort then 1 else PickaxeCarry.targetFor(st.tool, st.character)", s)
        parity(self)
if __name__ == "__main__":
    unittest.main()
