"""Pickaxe feel pass 80 round 03: Carry tierKeyFor matches only exact strings, no default (TEST ONLY)."""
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
class PickaxeFeelPass80Round03Test(unittest.TestCase):
    def test_round_03_carry_tier_key_for(self):
        c = code(CARRY)
        self.assertIn("local function tierKeyFor(tool)", c)
        h = fn(c, "local function tierKeyFor(tool)", "function PickaxeCarry.step(dt)")
        self.assertIn('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then', h)
        self.assertIn('local raw = tool:GetAttribute("Tier")', h)
        self.assertIn('if type(raw) ~= "string" then', h)
        self.assertIn('if key == raw then', h)
        self.assertIn("return key", h)
        self.assertNotIn("lower(", h)
        self.assertNotIn("string.lower", h)
        self.assertEqual(h.count("return nil"), 4)
        parity(self)
if __name__ == "__main__":
    unittest.main()
