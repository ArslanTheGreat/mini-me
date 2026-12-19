"""Pickaxe feel pass 80 round 18: every tier glow is valid and the break boost runs for all tiers (TEST ONLY)."""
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
class PickaxeFeelPass80Round18Test(unittest.TestCase):
    def test_round_18_tier_look(self):
        ladder = LADDER.read_text(encoding="utf-8")
        glows = re.findall(r'key = "([a-z]+)".*?glow = \{ (\d+), (\d+), (\d+) \}', ladder)
        self.assertEqual([g[0] for g in glows], TIERS)
        for key, r, g, b in glows:
            rgb = (int(r), int(g), int(b))
            self.assertGreaterEqual(max(rgb), 168, key)
            self.assertGreater(sum(rgb), 300, key)
        c = code(CLIENT)
        self.assertIn("local row = Juice.PROFILES[key]", c)
        self.assertIn("typeof(row.glow) == \"Color3\"", c)
        on = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("local breakingHit = breaking == true", on)
        self.assertIn("state.impactBreaking = breakingHit", on)
        frame = fn(c, "local function impactFrameFlash()", "local function shake(")
        self.assertIn("local breakFrameHold = math.clamp(finiteNumber(CONFIG.breakImpactFrameHold, 1.15), 1, 1.4)", frame)
        sl = fn(c, "local function slash", "local function sparks")
        self.assertGreaterEqual(sl.count("if state.impactBreaking == true then"), 12)
        parity(self)
if __name__ == "__main__":
    unittest.main()
