"""Pickaxe feel pass 109 round 18: pass 109 ready lines are top-level once each and absent from respawn and fight paths (TEST ONLY)."""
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
class PickaxeFeelPass109Round18Test(unittest.TestCase):
    def test_round_18_ready_top(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_109", ct)
        self.assertIn("FEEL_PASS_109", jt)
        cl = [ln for ln in ct.splitlines() if "[Carry] feel pass 109 ready:" in ln]
        jl = [ln for ln in jt.splitlines() if "[Juice] feel pass 109 ready:" in ln]
        self.assertEqual(len(cl), 1)
        self.assertEqual(len(jl), 1)
        self.assertFalse(cl[0].startswith("\t"))
        self.assertFalse(jl[0].startswith("\t"))
        self.assertTrue(cl[0].startswith('printFeel109ReadyOnce("'))
        self.assertTrue(jl[0].startswith('printFeel109ReadyOnce("'))
        self.assertEqual(ct.count("[Carry] feel pass 109 ready:"), 1)
        self.assertEqual(jt.count("[Juice] feel pass 109 ready:"), 1)
        for src in (nblock(j, "local function onImpact"), nblock(j, "local function slash"), nblock(j, "local function hitSound"), nblock(j, "local function swingSlash"), nblock(j, "local function watchCharacter"), block(ct, "player.CharacterAdded:Connect", 'print("[Carry] feel pass 72 ready:')):
            self.assertNotIn("feel pass 109 ready", src)
            self.assertNotIn("printFeel109ReadyOnce", src)
        parity(self)
if __name__ == "__main__":
    unittest.main()
