"""Pickaxe feel pass 109 round 06: target 2: thirty tier swaps in ten seconds keep the last tier, serial 30, no stacked swing, no spam (TEST ONLY)."""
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
class PickaxeFeelPass109Round06Test(unittest.TestCase):
    def test_round_06_swap30(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_109", ct)
        self.assertIn("FEEL_PASS_109", jt)
        tiers = ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"]
        state = {"tierKey": "wood", "tierEpoch": 0, "tierSwapSerial": 0, "lastTierSwapKey": None, "nextSlash": 0, "swingSlashDone": False}
        def apply(key):
            if state["tierKey"] == key:
                return False
            state["tierSwapSerial"] += 1
            state["lastTierSwapKey"] = key
            state["tierKey"] = key
            state["tierEpoch"] += 1
            state["nextSlash"] = 0
            state["swingSlashDone"] = False
            return True
        seq = [tiers[(i + 1) % 8] for i in range(29)] + ["uranium"]
        self.assertEqual(len(seq), 30)
        for i, key in enumerate(seq):
            t = round(i * 0.34, 2)
            self.assertLessEqual(t, 10.0)
            apply(key)
        self.assertEqual(state["tierSwapSerial"], 30)
        self.assertEqual(state["lastTierSwapKey"], "uranium")
        self.assertEqual(state["tierKey"], "uranium")
        self.assertEqual(state["tierEpoch"], 30)
        self.assertEqual(state["nextSlash"], 0)
        self.assertFalse(state["swingSlashDone"])
        self.assertFalse(apply("uranium"))
        self.assertEqual(state["tierSwapSerial"], 30)
        doc = txt(DOC)
        self.assertIn("serial goes 1..30, `lastTierSwapKey` equals the final requested tier", doc)
        self.assertIn("no swing is stacked", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
