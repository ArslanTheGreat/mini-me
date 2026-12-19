"""Pickaxe feel pass 80 round 15: bind reports the exact tool tier key or unknown (TEST ONLY)."""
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
class PickaxeFeelPass80Round15Test(unittest.TestCase):
    def test_round_15_bind_tier_print(self):
        bind = fn(code(CLIENT), "local function bindTool(tool)", "local function releaseTool()")
        self.assertIn("state.tierKey = tierKeyOf(tool)", bind)
        self.assertIn('print(string.format("[Juice] %s tier: %s", tool.Name, state.tierKey or "unknown"))', bind)
        self.assertIn('print(string.format("[Juice] %s in hand: hit juice on", tool.Name))', bind)
        self.assertLess(bind.index("state.tool = tool"), bind.index("state.tierKey = tierKeyOf(tool)"))
        self.assertLess(bind.index("[Juice] %s in hand: hit juice on"), bind.index("[Juice] %s tier: %s"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
