"""Pickaxe feel pass 84 round 20: pass 84 scope, parity, protected juice and Carry untouched (TEST ONLY)."""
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
def server_points(pick, hits_before):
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
    return points
class PickaxeFeelPass84Round20Test(unittest.TestCase):
    def test_round_20_scope(self):
        parity(self)
        cj = code(CLIENT)
        self.assertNotIn("SetAttribute", cj)
        self.assertNotIn("R15", cj)
        self.assertNotIn(".Transform", cj)
        self.assertIn("local FEEL_PASS_84 = 84", cj)
        self.assertIn("[Juice] feel pass 84 ready:", CLIENT.read_text(encoding="utf-8"))
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertIn("local function hitNumberPoints", cj)
        self.assertIn("local function clearNumberPool", cj)
        self.assertIn("local function watchPanelOpen", cj)
        self.assertIn("local function numberOrigin", cj)
        self.assertNotIn("MineLifeClient", cj)
if __name__ == "__main__":
    unittest.main()
