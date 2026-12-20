"""Pickaxe feel pass 105 round 13: target 3: fallback mesh keeps the live tier profile, arc weight and down/left/right visuals with no error (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
TIERS = BETA / "shared/PickaxeTiers.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
CONFIG = BETA / "shared/Config.luau"
PHYSICAL = BETA / "server/PhysicalMining.luau"
HIT = BETA / "shared/PickaxeHit.luau"
DOC = ROOT / "docs/PICKAXE-FEEL-PASS105.md"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
ROWS = [("wood", 0, 0, 1.00, 0.900), ("stone", 250, 20, 1.03, 0.874), ("copper", 650, 45, 1.07, 0.841), ("iron", 1600, 100, 1.11, 0.811), ("gold", 3800, 220, 1.15, 0.783), ("crystal", 9000, 500, 1.19, 0.756), ("obsidian", 21000, 1200, 1.24, 0.726), ("uranium", 48000, 3000, 1.28, 0.703)]
BORROW = {"wood": "starter", "stone": "starter", "copper": "steel", "iron": "steel", "gold": "titanium", "crystal": "titanium", "obsidian": "obsidian", "uranium": "void"}
def trail_width(i):
    return 1.00 + 0.50 * (i / 7)
def pitch_for(i):
    return min(1.08, max(0.96, 1.08 - (trail_width(i) - 1.00) * 0.24))
def arc_for(i):
    return min(1.3, max(1, 1 + (trail_width(i) - 1.00) * 0.40))
def missing_pass(keys, templates_missing):
    seen = []
    for key in keys:
        template = BORROW[key]
        if template in templates_missing and key not in seen:
            seen.append(key)
    return seen
class PickaxeFeelPass105Round13Test(unittest.TestCase):
    def test_round_13_visual_fallback(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_105", ct)
        self.assertIn("FEEL_PASS_105", jt)
        j, jt, p = code(CLIENT), txt(CLIENT), txt(PICKAXE)
        prof = block(j, "local function profileNow()", "local function isDarkTier")
        self.assertIn("tierKeyInHand()", prof)
        self.assertIn("Juice.PROFILES[key]", prof)
        self.assertIn("local tierArcWeight = tierArcFor(profileNow().key)", j)
        self.assertLess(j.index("local radius = slashRadius * feel.radiusScale"), j.index("local tierArcWeight = tierArcFor(profileNow().key)"))
        self.assertLess(j.index("local thickness = slashThickness * feel.thicknessScale"), j.index("local tierArcWeight = tierArcFor(profileNow().key)"))
        for line in ("radius = radius * tierArcWeight", "length = length * tierArcWeight", "thickness = thickness * tierArcWeight"):
            self.assertIn(line, j)
        self.assertIn('tool:SetAttribute("HandleKind", template and "mesh" or "parts")', p)
        self.assertNotIn("MeshPart", jt)
        self.assertNotIn("error(", nblock(j, "local function tierArcFor"))
        doc = txt(DOC)
        self.assertIn("down/left/right shape stay intact with no missing-model visual fault and no error", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
