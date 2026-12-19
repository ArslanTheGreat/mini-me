"""Pickaxe feel pass 96 round 17: physical break toast comes after collapse and break sound and before break impact (TEST ONLY)."""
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
class PickaxeFeelPass96Round17Test(unittest.TestCase):
    def test_round_17_physical_toast(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_96", ct)
        self.assertIn("FEEL_PASS_96", jt)
        p = txt(PHYS)
        hit = p[p.index("if hits >= needed then"):p.index("-- PASS 335")]
        self.assertLess(hit.index("collapse(seam, tier, rank)"), hit.index("breakSound(seam, tier)"))
        self.assertLess(hit.index("breakSound(seam, tier)"), hit.index("popCore(seam, player, tier)"))
        self.assertLess(hit.index("popCore(seam, player, tier)"), hit.index("fx:FireClient(player, face, tier, tool.trail, true)"))
        pop = block(p, "local function popCore", "function PhysicalMining.looseCore")
        self.assertLess(pop.index("spawnCore("), pop.index('pcall(Save.toast, player, "Found a "'))
        self.assertLess(pop.index('pcall(Save.toast, player, "Found a "'), pop.index("pop:FireAllClients"))
        self.assertIn("breaking", p)
        parity(self)
if __name__ == "__main__":
    unittest.main()
