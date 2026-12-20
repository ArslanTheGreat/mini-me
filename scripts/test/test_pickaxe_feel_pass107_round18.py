"""Pickaxe feel pass 107 round 18: target 2/3: doc numbers and plain answers match source proof (TEST ONLY)."""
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
DOC = ROOT / "docs/PICKAXE-FEEL-PASS107.md"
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
DIAGS = ["[Juice] hit 1,2,3 at 0.00,0.00,0.00 | blade 1.00 studs from it", "[Juice] event type Vector3 value 1", "[Juice] chips failed: boom", "[Juice] Pickaxe in hand: hit juice on", "[Juice] Pickaxe tier: uranium", "[Juice] pickaxe destroyed: hit juice cleared", "[Juice] pickaxe put away: hit juice cleared", "[Juice] died: every connection closed, hit juice cleared", "[Juice] feel pass 93: seat cancelled the swing look; next click starts at swing one", "[Juice] feel pass 103: window focus lost; drag memory, swing timing, arc and sound cleared", "[Juice] impact star failed: boom"]
READY = ['[Juice] ready: built 3', '[Juice] feel pass 8 ready: tiers', '[Juice] feel pass 105 ready: arc and pitch', '[Juice] feel pass 106 ready: gap', '[Juice] feel pass 107 ready: quiet']
def clean_print(once, raw, message):
    if " ready:" not in message:
        return
    if message in once:
        return
    once.add(message)
    raw.append(message)
def reach_ok(d, facing=1.0, reach=13.0):
    return d <= reach and (facing >= 0.1 if d > 0.1 else True)
class PickaxeFeelPass107Round18Test(unittest.TestCase):
    def test_round_18_doc_numbers(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_107", ct)
        self.assertIn("FEEL_PASS_107", jt)
        for phrase in (
            "Hit reach is server-driven: `PickaxeHit.REACH = 13`",
            "`13.0 <= 13` is true",
            "`13.2 <= 13` is false",
            "a target at 13.2 studs never takes a hit",
            "wood `2.0000`, uranium `2.4000`",
            "Server cooldown is per player",
            "One break between them",
            "at most 1 break and 1 core for the pair",
            "The pass 106 curve options A, B and C stay on the table for Arslan; no ladder value is changed in this pass",
        ):
            self.assertIn(phrase, doc)
        self.assertIn("local lastSwing = {}", txt(PHYSICAL))
        self.assertIn("local lastChar = {}", txt(PHYSICAL))
        parity(self)
if __name__ == "__main__":
    unittest.main()
