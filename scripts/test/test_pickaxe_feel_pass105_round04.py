"""Pickaxe feel pass 105 round 04: target 1: attach, noteTierChange and step report missing tiers and keep one carry state with no ghost (TEST ONLY)."""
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
class PickaxeFeelPass105Round04Test(unittest.TestCase):
    def test_round_04_no_ghost(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_105", ct)
        self.assertIn("FEEL_PASS_105", jt)
        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn("reportMissingTier(tool, tierNow)", nt)
        self.assertLess(nt.index("reportMissingTier(tool, tierNow)"), nt.index("if st.tierKey == tierNow then"))
        st = block(c, "function PickaxeCarry.step(dt)", "function PickaxeCarry.attach(tool, character)")
        self.assertIn("reportMissingTier(tool, st.tierKey)", st)
        at = block(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertIn("reportMissingTier(tool, tierKeyFor(tool))", at)
        self.assertEqual(at.count("state = st"), 1)
        self.assertNotIn("Transparency = 1", c)
        r = block(c, "local function resolve(st)", "local function dropStrayRightGrip")
        self.assertIn("BasePart", r)
        self.assertIn("HGGrip", r)
        self.assertNotIn("state = nil", at)
        parity(self)
if __name__ == "__main__":
    unittest.main()
