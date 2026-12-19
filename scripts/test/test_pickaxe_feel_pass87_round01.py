"""Pickaxe feel pass 87 round 01: server plain seam hit order is attrs then one Impact false (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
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
class PickaxeFeelPass87Round01Test(unittest.TestCase):
    def test_round_01_plain_order(self):
        s = code(SERVER)
        seam_hit = s[s.index("seam:SetAttribute(\"MineStr\", hits)"):s.index("fx:FireClient(player, face, tier, tool.trail, true)")]
        self.assertLess(seam_hit.index('seam:SetAttribute("MineStr", hits)'), seam_hit.index('seam:SetAttribute("LastHitPoints", points)'))
        self.assertLess(seam_hit.index('seam:SetAttribute("LastHitPoints", points)'), seam_hit.index("fx:FireClient(player, face, tier, tool.trail, false)"))
        self.assertIn('fx:FireClient(player, face, tier, tool.trail, false)', seam_hit)
        self.assertNotIn('fx:FireClient(player, face, tier, tool.trail, true)', seam_hit[:seam_hit.index('fx:FireClient(player, face, tier, tool.trail, false)')])
        self.assertIn("local lastBreakShown = false", code(CLIENT))
        parity(self)
if __name__ == "__main__":
    unittest.main()
