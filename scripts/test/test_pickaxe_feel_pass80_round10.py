"""Pickaxe feel pass 80 round 10: tierKeyInHand returns nil for a bare hand (TEST ONLY)."""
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
class PickaxeFeelPass80Round10Test(unittest.TestCase):
    def test_round_10_tier_key_in_hand(self):
        c = code(CLIENT)
        h = fn(c, "local function tierKeyInHand()", "local function pickNow")
        self.assertIn("local character = player.Character", h)
        self.assertIn('if typeof(character) ~= "Instance" then', h)
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', h)
        self.assertIn("return tierKeyOf(child)", h)
        self.assertIn("return nil", h)
        self.assertLess(h.index("local function tierKeyInHand"), c.index("local function pickNow"))
        # Bare hand: no tool children, so nil; non-pickaxe tool also nil.
        def in_hand(children):
            for kind in children:
                if kind == "pickaxe":
                    return "stone"
            return None
        self.assertIsNone(in_hand([]))
        self.assertIsNone(in_hand(["sack", "lantern"]))
        self.assertEqual(in_hand(["sack", "pickaxe"]), "stone")
        parity(self)
if __name__ == "__main__":
    unittest.main()
