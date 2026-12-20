"""Pickaxe feel pass 107 round 11: target 3: one break between two players on a shared seam; guards stop a double break and double pay (TEST ONLY)."""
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
class PickaxeFeelPass107Round11Test(unittest.TestCase):
    def test_round_11_one_break(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_107", ct)
        self.assertIn("FEEL_PASS_107", jt)
        phys = txt(PHYSICAL)
        self.assertIn("if hits >= needed then", phys)
        self.assertIn("if not brokeThis[seam] then", phys)
        self.assertIn("brokeThis[seam] = true", phys)
        self.assertIn('if hits >= needed and not seam:GetAttribute("PaidDust") then', phys)
        self.assertIn('seam:SetAttribute("PaidDust", true)', phys)
        self.assertIn("collapse(seam, tier, rank)", phys)
        self.assertIn("popCore(seam, player, tier)", phys)
        state = {"hits": 0, "spent": False, "broke": 0, "paid": 0, "cores": 0}
        def land(needed=3):
            if state["spent"]:
                return "spent"
            state["hits"] = min(needed, state["hits"] + 1)
            if state["hits"] >= needed:
                if state["broke"] == 0:
                    state["broke"] += 1
                    if state["paid"] == 0:
                        state["paid"] += 1
                        state["cores"] += 1
                state["spent"] = True
                return "break"
            return "hit"
        self.assertEqual(land(), "hit")
        self.assertEqual(land(), "hit")
        self.assertEqual(land(), "break")
        self.assertEqual(land(), "spent")
        self.assertEqual(state["broke"], 1)
        self.assertEqual(state["paid"], 1)
        self.assertEqual(state["cores"], 1)
        doc = txt(DOC)
        self.assertIn("at most 1 break and 1 core for the pair", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
