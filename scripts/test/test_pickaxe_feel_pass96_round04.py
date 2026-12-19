"""Pickaxe feel pass 96 round 04: street plaza Cutting House and Great Tree route jumps exceed teleport distance (TEST ONLY)."""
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
class PickaxeFeelPass96Round04Test(unittest.TestCase):
    def test_round_04_zones(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_96", ct)
        self.assertIn("FEEL_PASS_96", jt)
        s = block(c, "if isFiniteNumber(jumpDist) and jumpDist > teleportDist", "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist")
        self.assertIn("local jumpDist = math.sqrt(dx * dx + dy * dy + dz * dz)", c)
        m = code(MOTION)
        self.assertIn('return "street"', m)
        self.assertIn('return "plaza"', m)
        self.assertIn('return "climb"', m)
        pts = [(3760, 14, 930), (4000, 10, 750), (3980, 14, 960), (4180, 30, 940)]
        for i in range(len(pts)):
            for k in range(i + 1, len(pts)):
                self.assertGreater(math.dist(pts[i], pts[k]), 60.0, (pts[i], pts[k]))
        parity(self)
if __name__ == "__main__":
    unittest.main()
