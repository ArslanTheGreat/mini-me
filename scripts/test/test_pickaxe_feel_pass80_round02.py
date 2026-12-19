"""Pickaxe feel pass 80 round 02: Carry TIER_KEYS maps all eight ladder ids in order (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
TIERS = ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"]
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def ladder_keys():
    raw = LADDER.read_text(encoding="utf-8")
    return re.findall(r'key = "([a-z]+)"', raw)
class PickaxeFeelPass80Round02Test(unittest.TestCase):
    def test_round_02_carry_tier_keys(self):
        c = code(CARRY)
        m = re.search(r"PickaxeCarry\.TIER_KEYS = \{ ([^}]*) \}", c)
        self.assertIsNotNone(m)
        keys = re.findall(r'"([a-z]+)"', m.group(1))
        self.assertEqual(keys, TIERS)
        self.assertEqual(keys, ladder_keys())
        parity(self)
if __name__ == "__main__":
    unittest.main()
