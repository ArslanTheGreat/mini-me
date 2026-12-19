"""Pickaxe feel pass 80 round 12: profileNow uses the exact tier profile row and a safe fallback (TEST ONLY)."""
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
class PickaxeFeelPass80Round12Test(unittest.TestCase):
    def test_round_12_profile_now(self):
        p = fn(code(CLIENT), "local function profileNow()", "local function shake(")
        self.assertIn("local key = tierKeyInHand()", p)
        self.assertIn("if key then", p)
        self.assertIn("local row = Juice.PROFILES[key]", p)
        self.assertIn("if type(row) == \"table\" and typeof(row.glow) == \"Color3\" then", p)
        self.assertIn("return row", p)
        self.assertIn("return Juice.profile(pickNow()) or Juice.PROFILES.wood", p)
        self.assertLess(p.index("Juice.PROFILES[key]"), p.index("Juice.profile(pickNow())"))
        self.assertLess(p.index("local function profileNow"), code(CLIENT).index("local function isDarkTier"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
