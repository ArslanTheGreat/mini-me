"""Pickaxe feel pass 108 round 15: target 4: visibleText guards every hit label and banner text write in Juice; no marker reaches a label (TEST ONLY)."""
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
class PickaxeFeelPass108Round15Test(unittest.TestCase):
    def test_round_15_text_paths(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_108", ct)
        self.assertIn("FEEL_PASS_108", jt)
        self.assertIn("local hitText = if critical then \"CRITICAL \" .. tostring(points) else tostring(points)", j)
        self.assertIn("label.Text = visibleText(hitText)", j)
        show = block(j, "local function showBannerNow(text: string)", "local function showBanner(text: string)")
        self.assertIn("text = visibleText(text)", show)
        self.assertIn("banner.Text = text", show)
        self.assertLess(show.index("text = visibleText(text)"), show.index("banner.Text = text"))
        writes = re.findall(r"(\w+)\.Text\s*=\s*([^\n]+)", j)
        allowed = {'""', "visibleText(hitText)", "text"}
        self.assertTrue(writes)
        for target, value in writes:
            self.assertIn(value.strip(), allowed, (target, value))
        self.assertEqual(j.count("label.Text = visibleText(hitText)"), 1)
        self.assertEqual(j.count("banner.Text = text"), 1)
        doc = txt(DOC)
        self.assertIn("It is applied to both player-visible text writes in the lane", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
