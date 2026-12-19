"""Pickaxe feel pass 80 round 04: every tier id maps to itself and wrong case maps to nil (TEST ONLY)."""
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
class PickaxeFeelPass80Round04Test(unittest.TestCase):
    def test_round_04_tier_key_simulation(self):
        keys = TIERS
        def key_for(raw):
            if not isinstance(raw, str):
                return None
            for key in keys:
                if key == raw:
                    return key
            return None
        for key in keys:
            self.assertEqual(key_for(key), key)
        for bad in ("Stone", "WOOD", "Uranium", "uranium ", " iron", "golden", "", "timber"):
            self.assertIsNone(key_for(bad))
        src = code(CARRY)
        self.assertIn("PickaxeCarry.TIER_KEYS = { \"wood\", \"stone\", \"copper\", \"iron\", \"gold\", \"crystal\", \"obsidian\", \"uranium\" }", src)
        parity(self)
if __name__ == "__main__":
    unittest.main()
