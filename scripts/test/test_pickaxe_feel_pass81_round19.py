"""Pickaxe feel pass 81 round 19: one arc and at most one fallback slash per swing under drops and rapid clicks (TEST ONLY)."""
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
class PickaxeFeelPass81Round19Test(unittest.TestCase):
    def test_round_19_one_arc_per_swing(self):
        c = code(CLIENT)
        oc = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("state.swingSlashDone = true", oc)
        self.assertLess(oc.index("if not state.swingSlashDone then"), oc.index("state.swingSlashDone = true"))
        # Model the pass 81 rules: watcher fresh frame + active combo, fallback impact, phase active.
        state = {"done": False, "last": None, "wall": None, "phase": None, "impactFrame": None, "slashFrame": None}
        arcs = []
        now = 0.0
        def slash(frame):
            if state["done"]:
                return
            state["done"] = True
            state["slashFrame"] = frame
            arcs.append(("slash", frame))
        def watch(frame, t, phase):
            nonlocal now
            now = t
            gap = isinstance(state["wall"], (int, float)) and (now - state["wall"]) > 0.25 and frame <= 3
            fresh = frame == 0 or (isinstance(state["last"], (int, float)) and frame < state["last"]) or gap
            if fresh and isinstance(state["last"], (int, float)):
                state["done"] = False
                state["impactFrame"] = None
                state["slashFrame"] = None
                if phase == "active":
                    slash(frame)
            state["last"] = frame
            state["wall"] = now
        def phase(p):
            if p == "active":
                if state["phase"] != "active":
                    slash(0)
            else:
                state["done"] = False
                state["last"] = None
                state["wall"] = None
                state["impactFrame"] = None
                state["slashFrame"] = None
            state["phase"] = p
        def impact(frame):
            state["impactFrame"] = frame
            if not state["done"]:
                slash(frame)
                state["impactFrame"] = frame
                state["slashFrame"] = frame
        # Swing 1 with a dropped middle frame and a late impact.
        phase("active")
        for f, t in ((0, 0.0), (1, 0.033), (9, 0.30)):
            watch(f, t, "active")
        impact(9)
        impact(9)
        phase("idle")
        # Swing 2 after an idle pause over the reset gap: the click phase arcs once, the late frame 4 does not arc again.
        phase("active")
        for f, t in ((4, 2.0), (5, 2.03)):
            watch(f, t, "active")
        impact(5)
        phase("idle")
        # Swing 3 rapid click at frame 0 during an active phase: exactly one fresh arc.
        phase("active")
        for f, t in ((0, 2.7), (1, 2.733), (2, 2.766)):
            watch(f, t, "active")
        impact(2)
        phase("idle")
        self.assertEqual([f for _, f in arcs], [0, 0, 0])
        self.assertEqual(len(arcs), 3)
        self.assertIsNone(state["impactFrame"])
        self.assertIsNone(state["slashFrame"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
