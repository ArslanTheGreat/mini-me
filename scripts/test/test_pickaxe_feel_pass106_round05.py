"""Pickaxe feel pass 106 round 05: target 2: live gap chain 0.900 to 0.703 is wired through ladder, tiers, config, server and client (TEST ONLY)."""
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
DOC = ROOT / "docs/PICKAXE-FEEL-PASS106.md"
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
    jf = s.find("\nfunction ", i + len(start))
    if j < 0 or (jf >= 0 and jf < j):
        j = jf
    return s[i:] if j < 0 else s[i:j]
ROWS = [("wood", 0, 0, 1.00, 0.900), ("stone", 250, 20, 1.03, 0.874), ("copper", 650, 45, 1.07, 0.841), ("iron", 1600, 100, 1.11, 0.811), ("gold", 3800, 220, 1.15, 0.783), ("crystal", 9000, 500, 1.19, 0.756), ("obsidian", 21000, 1200, 1.24, 0.726), ("uranium", 48000, 3000, 1.28, 0.703)]
MATCH_GAPS = [0.900, 0.874, 0.33615, 0.13656, 0.05750, 0.02428, 0.01040, 0.00455]
def swings(pick, needed):
    hits = 0; n = 0
    while hits < needed and n < 100:
        n += 1
        progression = 1 + ((max(1, min(8, pick)) - 1) // 2)
        hits += progression
        if pick >= 2 and hits % 3 == 0:
            hits += 1
        if pick >= 2 and hits % 2 == 0:
            hits += 1
        hits = min(hits, needed)
    return n
class PickaxeFeelPass106Round05Test(unittest.TestCase):
    def test_round_05_gap_chain(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_106", ct)
        self.assertIn("FEEL_PASS_106", jt)
        ladder, tiers, cfg, phys, ml = txt(LADDER), txt(TIERS), txt(CONFIG), txt(PHYSICAL), txt(MINELIFE)
        self.assertIn("PickaxeLadder.GAP_BASE = 0.900", ladder)
        self.assertIn("PickaxeLadder.GAP_MIN = 0.70", ladder)
        self.assertIn("local raw = PickaxeLadder.GAP_BASE / math.max(0.01, row.speed)", ladder)
        self.assertIn("return math.max(PickaxeLadder.GAP_MIN, math.min(PickaxeLadder.GAP_BASE, gap))", ladder)
        self.assertIn("gap = Ladder.gapFor(i),", tiers)
        self.assertIn("toolSwingGap = { PickaxeLadder.gapFor(1), PickaxeLadder.gapFor(2)", cfg)
        self.assertIn("TOOL[i] = { gap = GAP[i], power = if i == 1 then 0 else 1", phys)
        self.assertIn("if last and now - last < tool.gap then", phys)
        self.assertIn("local readyAt = workspace:GetServerTimeNow() + tool.gap", phys)
        g = block(ml, "local function swingGap(): number", "local function swing(press)")
        self.assertIn('tool:GetAttribute("Cooldown")', g)
        self.assertIn("PickaxeTiers.forPick(pickTier())", g)
        self.assertIn("record and record.gap", g)
        self.assertIn("nextSwingAt = now + swingGap()", ml)
        self.assertIn("now >= nextSwingAt", ml)
        self.assertIn("local swing = folder:WaitForChild", ml) or None
        parity(self)
if __name__ == "__main__":
    unittest.main()
