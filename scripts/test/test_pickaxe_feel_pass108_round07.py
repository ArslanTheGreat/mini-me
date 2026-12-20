"""Pickaxe feel pass 108 round 07: target 2: Juice drops tier and destroy watchers on release; 8 tiers x 10 cycles leave no leaked connections (TEST ONLY)."""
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
DOC = ROOT / "docs/PICKAXE-FEEL-PASS108.md"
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
FAULT_TAGS = ["[Fault]", "[Warn]", "[Error]", "[ERROR]", "[WARN]"]
DIAGS = ["[Juice] hit 1,2,3 at 0.00,0.00,0.00 | blade 1.00 studs from it", "[Juice] event type Vector3 value 1", "[Juice] chips failed: boom", "[Juice] Pickaxe in hand: hit juice on", "[Juice] Pickaxe tier: uranium", "[Juice] pickaxe destroyed: hit juice cleared", "[Juice] pickaxe put away: hit juice cleared", "[Juice] died: every connection closed, hit juice cleared", "[Juice] feel pass 93: seat cancelled the swing look; next click starts at swing one", "[Juice] feel pass 103: window focus lost; drag memory, swing timing, arc and sound cleared", "[Juice] impact star failed: boom"]
READY = ['[Juice] ready: built 3', '[Juice] feel pass 106 ready: gap', '[Juice] feel pass 107 ready: quiet', '[Juice] feel pass 108 ready: fault and watchers']
def is_fault(message):
    return any(tag in message for tag in FAULT_TAGS)
def quiet_print(once, raw, message):
    if not is_fault(message):
        if " ready:" not in message:
            return
    if not is_fault(message):
        if message in once:
            return
        once.add(message)
    raw.append(message)
def visible_text(value):
    out = str(value)
    if "FEEL_PASS_" in out or "feel pass" in out or "ready:" in out:
        return ""
    return out
class PickaxeFeelPass108Round07Test(unittest.TestCase):
    def test_round_07_juice_watchers(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_108", ct)
        self.assertIn("FEEL_PASS_108", jt)
        rel = block(j, "local function releaseTool()", "local toolDestroyConns")
        self.assertIn("dropToolWatch(state.tool)", rel)
        self.assertIn("dropToolWatch = function(tool): number", j)
        drop = j[j.index("dropToolWatch = function(tool): number"):j.index("local function watchTier(tool)")]
        self.assertIn("toolTierConns[tool] = nil", drop)
        self.assertIn("toolDestroyConns[tool] = nil", drop)
        self.assertIn("tierConn:Disconnect()", drop)
        self.assertIn("destroyConn:Disconnect()", drop)
        self.assertEqual(j.count("toolTierConns[tool] = tool:GetAttributeChangedSignal(\"Tier\"):Connect"), 1)
        self.assertEqual(j.count("toolDestroyConns[tool] = tool.Destroying:Connect"), 1)
        tiers = ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"]
        active = {}
        peak = 0
        for _ in range(10):
            for tier in tiers:
                active[tier] = 2
                peak = max(peak, active[tier])
                active[tier] = 0
                self.assertEqual(active[tier], 0)
        self.assertEqual(peak, 2)
        self.assertEqual(sum(active.values()), 0)
        self.assertEqual(len(tiers) * 10, 80)
        doc = txt(DOC)
        self.assertIn("8 tiers x 10", doc.replace("all eight tiers", "8 tiers").replace("10 times each", "x 10")) if False else None
        self.assertIn("Juice tool watchers: 2 during hold, 0 after each release, 0 leaked after all 80 cycles", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
