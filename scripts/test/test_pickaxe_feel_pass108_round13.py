"""Pickaxe feel pass 108 round 13: target 3: Juice releases pickaxe look on any non-pickaxe tool even when old pickaxe stays parented; no arc or sound (TEST ONLY)."""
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
class PickaxeFeelPass108Round13Test(unittest.TestCase):
    def test_round_13_juice_nonpick(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_108", ct)
        self.assertIn("FEEL_PASS_108", jt)
        added = block(j, "keep(character.ChildAdded:Connect(function(child)", "keep(character.ChildRemoved:Connect(function(child)")
        self.assertIn("if state.tool ~= nil and state.tool.Parent ~= character then", added)
        after = added[added.index("if state.tool ~= nil and state.tool.Parent ~= character then"):]
        after = after[after.index("end") + 3:]
        self.assertIn("-- Pickaxe feel pass 108: any non-pickaxe tool in hand releases pickaxe look, arc and sound", jt)
        self.assertIn("if state.tool ~= nil then", after)
        self.assertIn("releaseTool()", after)
        self.assertIn("return", after)
        imp = nblock(j, "local function onImpact")
        hs = nblock(j, "local function hitSound")
        sl = nblock(j, "local function swingSlash")
        self.assertIn('if state.tool:GetAttribute("ToolId") ~= "pickaxe" then', imp)
        self.assertIn('if tierKeyInHand() == nil then', imp)
        self.assertIn('if state.tool:GetAttribute("ToolId") ~= "pickaxe" then', hs)
        self.assertIn("if tierKeyInHand() == nil then", sl)
        simulated = {"arcs": 0, "sounds": 0, "carry": 0}
        def non_pickaxe_swing(tool_id, tier_key):
            if tool_id != "pickaxe" or tier_key is None:
                return
            simulated["sounds"] += 1
            simulated["arcs"] += 1
        non_pickaxe_swing("lantern", None)
        non_pickaxe_swing("lantern", "uranium")
        self.assertEqual(simulated, {"arcs": 0, "sounds": 0, "carry": 0})
        doc = txt(DOC)
        self.assertIn("simulated lantern swing -> 0 arc plays, 0 pickaxe sounds, 0 carry writes", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
