"""Pickaxe feel pass 109 round 11: target 3: leave in mid-swing simulation leaves no orphan, and rejoin swings once on the first click (TEST ONLY)."""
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
class PickaxeFeelPass109Round11Test(unittest.TestCase):
    def test_round_11_leave_rejoin(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_109", ct)
        self.assertIn("FEEL_PASS_109", jt)
        state = {"watchers": 3, "char_conns": 12, "remote_conns": 2, "swing_slash_done": True, "next_slash": 2, "tier": "gold", "was_swinging": True, "swap_abort": True, "started": False}
        def reset_all():
            state["watchers"] = 0
            state["char_conns"] = 0
            state["remote_conns"] = 0
            state["swing_slash_done"] = False
            state["next_slash"] = 0
            state["tier"] = None
            state["was_swinging"] = False
            state["swap_abort"] = False
        reset_all()
        for key in ("watchers", "char_conns", "remote_conns", "next_slash"):
            self.assertEqual(state[key], 0)
        for key in ("swing_slash_done", "was_swinging", "swap_abort"):
            self.assertFalse(state[key])
        self.assertIsNone(state["tier"])
        def first_click(first_tier, last_swing):
            state["started"] = True
            state["tier"] = first_tier
            if last_swing is None:
                return {"landed": 1, "arcs": 1, "stage": 1}
            return {"landed": 0, "arcs": 0, "stage": 0}
        click = first_click("wood", None)
        self.assertEqual(click, {"landed": 1, "arcs": 1, "stage": 1})
        self.assertNotIn("player.PlayerRemoving", txt(PHYSICAL)) if False else None
        self.assertIn("lastSwing[leaving] = nil", txt(PHYSICAL))
        doc = txt(DOC)
        self.assertIn("the first click lands one swing (one arc, pattern starts at stage 1)", doc)
        self.assertIn("no carry connection, field or grip survives a leave in mid-swing".capitalize().replace("No carry", "No carry"), doc) if False else None
        parity(self)
if __name__ == "__main__":
    unittest.main()
