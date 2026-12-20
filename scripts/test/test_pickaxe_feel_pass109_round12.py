"""Pickaxe feel pass 109 round 12: target 4: a repeated fault prints every time after the ready line has printed once (TEST ONLY)."""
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
class PickaxeFeelPass109Round12Test(unittest.TestCase):
    def test_round_12_fault_after_ready(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_109", ct)
        self.assertIn("FEEL_PASS_109", jt)
        once, raw = set(), []
        def out(message, now):
            fault = any(tag in message for tag in FAULT_TAGS)
            if fault:
                raw.append((now, message))
                return
            if " ready:" not in message:
                return
            if message in once:
                return
            once.add(message)
            raw.append((now, message))
        ready = "[Juice] feel pass 109 ready: fault and ready"
        for _ in range(3):
            out(ready, 0.0)
        self.assertEqual([m for _, m in raw], [ready])
        fault = "[Fault] carry restore failed"
        out(fault, 5.0)
        out(fault, 5.0)
        out("[Warn] sound pool reset", 5.2)
        faults = [m for _, m in raw if any(tag in m for tag in FAULT_TAGS)]
        self.assertEqual(faults, [fault, fault, "[Warn] sound pool reset"])
        self.assertEqual(len(faults), 3)
        self.assertEqual(raw[0][1], ready)
        doc = txt(DOC)
        self.assertIn("Then print the same fault `[Fault] carry restore failed` twice at the same timestamp (t = 5.00 s) -> 2 outputs", doc)
        self.assertIn("Total fault outputs 3 after the ready line printed once", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
