"""Pickaxe feel pass 81 round 17: HG_PickSwingReset watcher clears timing and look before clearLook (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass81Round17Test(unittest.TestCase):
    def test_round_17_reset_watcher(self):
        c = code(CLIENT)
        w = fn(c, 'character:GetAttributeChangedSignal("HG_PickSwingReset")', 'character:GetAttributeChangedSignal("HG_SwingFrameNow")')
        for line in ("state.swingSlashDone = false", "state.lastComboPhase = nil", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.impactFrame = nil", "state.slashFrame = nil", "clearLook()"):
            self.assertIn(line, w)
        self.assertLess(w.index("state.slashFrame = nil"), w.index("clearLook()"))
        self.assertLess(w.index("HG_PickSwingReset"), c.index('if character:GetAttribute("HG_ComboPhase") == "active" then'))
        # Teleport or cancel: a late same-frame hit cannot start an arc, the next click frame 0 does once.
        state = {"done": True, "last": 14, "wall": 5.0, "arcs": []}
        def reset():
            state.update(done=False, last=None, wall=None)
        reset()
        self.assertEqual((state["done"], state["last"], state["wall"]), (False, None, None))
        def watch(frame, now, phase="active"):
            gap = isinstance(state["wall"], (int, float)) and (now - state["wall"]) > 0.25 and frame <= 3
            fresh = frame == 0 or (isinstance(state["last"], (int, float)) and frame < state["last"]) or gap
            if fresh and isinstance(state["last"], (int, float)):
                state["done"] = False
                if phase == "active":
                    state["arcs"].append(frame)
                    state["done"] = True
            state["last"] = frame
            state["wall"] = now
        if not state["done"]:
            state["done"] = True
            state["arcs"].append(0)
        watch(0, 5.1)
        watch(1, 5.13)
        self.assertEqual(state["arcs"], [0])
        parity(self)
if __name__ == "__main__":
    unittest.main()
