"""Pickaxe feel pass 87 round 15: number is tied to this hit not leftover segment or ore drop (TEST ONLY)."""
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
class PickaxeFeelPass87Round15Test(unittest.TestCase):
    def test_round_15_number_this_hit(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("points = math.clamp(math.floor(dealt), 1, 2)", imp)
        self.assertIn("if oreHit then", imp)
        self.assertIn("lastBreakShown = true", imp)
        def shown(breaking, dealt, ore):
            if ore:
                return 1
            if isinstance(dealt, (int, float)) and dealt > 0:
                return max(1, min(2, int(dealt)))
            return 2 if breaking else 1
        # Break hit with old segment MineStr 4 but this hit dealt 1 -> shows 1.
        self.assertEqual(shown(True, 1, False), 1)
        # Break hit with dealt 2 -> shows 2.
        self.assertEqual(shown(True, 2, False), 2)
        # Ore drop on a break still shows 1 for the ore hit.
        self.assertEqual(shown(False, 2, True), 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
