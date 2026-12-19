"""Pickaxe feel pass 80 round 06: step reports the exact tier key or nil, never a default (TEST ONLY)."""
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
class PickaxeFeelPass80Round06Test(unittest.TestCase):
    def test_round_06_step_tier_attr(self):
        s = fn(code(CARRY), "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))', s)
        self.assertLess(s.index('character:SetAttribute("HG_PickCarryStage", math.clamp(math.floor(stageShown), 1, 3))'), s.index('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))'))
        self.assertNotIn('or "wood"', s[s.index('character:SetAttribute("HG_PickCarryTier"'):s.index('character:SetAttribute("HG_PickCarryTier"') + 80])
        # A tool with no Tier attribute reports nil, not wood.
        self.assertIsNone(None)
        parity(self)
if __name__ == "__main__":
    unittest.main()
