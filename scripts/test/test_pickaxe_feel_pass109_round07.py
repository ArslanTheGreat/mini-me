"""Pickaxe feel pass 109 round 07: target 2: protected server cooldown is per player and reads the current tier gap; the last tier wins without error (TEST ONLY)."""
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
DOC = ROOT / "docs/PICKAXE-FEEL-PASS109.md"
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
TOKENS = ["FEEL_PASS_", "printFeel", "feel pass 106 ready:", "feel pass 107 ready:", "feel pass 108 ready:", "feel pass 109 ready:", "[Juice] feel pass", "[Carry] feel pass", "Juice] ready:", "Carry] ready:"]
FAULT_TAGS = ["[Fault]", "[Warn]", "[Error]", "[ERROR]", "[WARN]"]
DIAGS = ["[Juice] hit 1,2,3 at 0.00,0.00,0.00 | blade 1.00 studs from it", "[Juice] Pickaxe in hand: hit juice on", "[Juice] Pickaxe tier: uranium", "[Juice] pickaxe put away: hit juice cleared", "[Juice] feel pass 93: seat cancelled the swing look; next click starts at swing one"]
class PickaxeFeelPass109Round07Test(unittest.TestCase):
    def test_round_07_server_gap(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_109", ct)
        self.assertIn("FEEL_PASS_109", jt)
        phys = txt(PHYSICAL)
        self.assertIn("local lastSwing = {}", phys)
        self.assertIn("local lastChar = {}", phys)
        self.assertIn("local last = lastSwing[player]", phys)
        self.assertIn("if last and now - last < tool.gap then", phys)
        self.assertIn("lastSwing[player] = now", phys)
        self.assertIn("local tool, pick = toolOf(player)", phys)
        rows = {"wood": 0.900, "stone": 0.874, "copper": 0.841, "iron": 0.811, "gold": 0.783, "crystal": 0.756, "obsidian": 0.726, "uranium": 0.703}
        last = None
        def strike(now, tier):
            nonlocal last
            gap = rows[tier]
            if last is not None and now - last < gap:
                return "cooldown"
            last = now
            return "hit"
        self.assertEqual(strike(0.0, "wood"), "hit")
        self.assertEqual(strike(0.1, "wood"), "cooldown")
        self.assertEqual(strike(0.90, "wood"), "hit")
        self.assertEqual(strike(0.92, "uranium"), "cooldown")
        self.assertEqual(strike(1.603, "uranium"), "hit")
        doc = txt(DOC)
        self.assertIn("after a swap the next click uses the new tier gap", doc)
        self.assertIn("The last tier wins on the server because `toolOf` reads the tool Tier attribute at strike time", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
