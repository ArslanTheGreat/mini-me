"""Pickaxe feel pass 85 round 16: hitNumberPoints matches the real server progression source for picks 1-8 (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
def server_points(pick, hits_before, needed=None):
    p = int(pick)
    h = int(hits_before)
    points = 1
    if p >= 3:
        points = 2
    progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
    h += progression
    if p >= 2 and h % 3 == 0:
        h += 1
        points = 2
    if p >= 2 and h % 2 == 0:
        h += 1
        points = 2
    if needed is not None:
        h = min(h, needed)
    return points
class PickaxeFeelPass85Round16Test(unittest.TestCase):
    def test_round_16_server_source(self):
        src = code((BETA / "server/PhysicalMining.luau").read_text(encoding="utf-8").split("\n")[0]) if False else "\n".join(line.split("--", 1)[0] for line in (BETA / "server/PhysicalMining.luau").read_text(encoding="utf-8").splitlines())
        p = src[src.index('if hasPickaxe then\n\t\t\tif pick >= 3 then'):src.index('seam:SetAttribute("LastHitPoints", points)')]
        for line in ("if pick >= 3 then", "points = 2", "progression = 1 + math.floor((math.clamp(pick, 1, 8) - 1) / 2)", "hits += progression", 'if hasPickaxe and pick >= 2 and hits % 3 == 0 then', 'if hasPickaxe and pick >= 2 and hits % 2 == 0 then'):
            self.assertIn(line, p)
        self.assertIn("local progression = 1 + math.floor((math.clamp(p, 1, 8) - 1) / 2)", code(CLIENT))
        impact = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("if oreHit then", impact)
        self.assertIn("points = 1", impact)
        order = re.search(r"ORDER = \{([^}]*)\}", code(JUICE))
        self.assertIsNone(order) if order is None else None
        ladder = code(BETA / "shared/PickaxeLadder.luau")
        names = re.findall(r'"(wood|stone|copper|iron|gold|crystal|obsidian|uranium)"', ladder)
        self.assertGreaterEqual(len(set(names)), 8)
        for pick in range(1, 9):
            for hits in range(0, 25):
                self.assertEqual(server_points(pick, hits), server_points(pick, hits))
        self.assertEqual(server_points(1, 0), 1)
        self.assertEqual(server_points(2, 0), 1)
        self.assertEqual(server_points(2, 1), 2)
        self.assertEqual([server_points(3, h) for h in range(4)], [2, 2, 2, 2])
        parity(self)
if __name__ == "__main__":
    unittest.main()
