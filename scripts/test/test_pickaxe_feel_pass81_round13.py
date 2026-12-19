"""Pickaxe feel pass 81 round 13: frame watcher keeps pass 78 lines and starts one arc on a fresh frame while active (TEST ONLY)."""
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
class PickaxeFeelPass81Round13Test(unittest.TestCase):
    def test_round_13_watcher_fresh_active(self):
        c = code(CLIENT)
        w = fn(c, 'character:GetAttributeChangedSignal("HG_SwingFrameNow")', 'character:GetAttributeChangedSignal("HG_ComboPhase")')
        self.assertIn('local frame = character:GetAttribute("HG_SwingFrameNow")', w)
        self.assertIn("local last = state.lastSwingFrame", w)
        self.assertIn('if frame == 0 or (type(last) == "number" and frame < last) then', w)
        self.assertIn("state.swingSlashDone = false", w)
        self.assertIn('local gapFresh = type(state.lastSwingWall) == "number" and (now - state.lastSwingWall) > 0.25 and frame <= 3', w)
        self.assertIn('local fresh = frame == 0 or (type(last) == "number" and frame < last) or gapFresh', w)
        self.assertIn('if character:GetAttribute("HG_ComboPhase") == "active" then', w)
        self.assertIn("swingSlash()", w)
        self.assertIn('if fresh and type(last) == "number" then', w)
        self.assertLess(w.index('if fresh and type(last) == "number" then'), w.index("swingSlash()"))
        self.assertLess(w.index("swingSlash()"), w.index("state.lastSwingFrame = frame"))
        # One swing's frames 0..20 play one arc; idle frames clear the memory; a rapid click at 0 starts the next.
        done = False
        arcs = []
        last = None
        wall = None
        now = 0.0
        def click(frame):
            nonlocal done, last, wall
            if not done:
                arcs.append(frame)
                done = True
        def watch(frame, phase="active"):
            nonlocal done, last, wall, now
            now += 0.033
            if phase != "active":
                last = None
                wall = None
                return
            gap = isinstance(wall, (int, float)) and (now - wall) > 0.25 and frame <= 3
            fresh = frame == 0 or (isinstance(last, (int, float)) and frame < last) or gap
            if fresh and isinstance(last, (int, float)):
                done = False
                if phase == "active":
                    click(frame)
            last = frame
            wall = now
        def idle():
            nonlocal done, last, wall
            done = False
            last = None
            wall = None
        click(0)
        for f in range(0, 21):
            watch(f)
        self.assertEqual(arcs, [0])
        idle()
        for f in (0, 1, 2):
            watch(f, "idle")
        self.assertEqual(arcs, [0])
        click(0)
        for f in (0, 1, 2):
            watch(f)
        self.assertEqual(arcs, [0, 0])
        parity(self)
if __name__ == "__main__":
    unittest.main()
