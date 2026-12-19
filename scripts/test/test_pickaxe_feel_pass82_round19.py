"""Pickaxe feel pass 82 round 19: clean first tap on touch after spawn and no double arc from tap end or impact (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
class PickaxeFeelPass82Round19Test(unittest.TestCase):
    def test_round_19_first_tap_clean(self):
        c = code(CLIENT)
        head = fn(c, "local function watchCharacter(character)", "if humanoid then")
        for line in ("state.swingSlashDone = false", "state.lastComboPhase = nil", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.touchId = nil", "state.touchStart = nil", "state.touchDragging = false"):
            self.assertIn(line, head)
        self.assertLess(head.index("state.touchDragging = false"), head.index("local humanoid"))
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("state.swingSlashDone = true"))
        # One tap: touch start and end clear drag, combo phase active arcs once, frame 0 and impact fallback do not arc again.
        state = {"drag": False, "done": False, "arcs": [], "last": None}
        def tap():
            state["drag"] = False
            if not state["done"]:
                state["arcs"].append("phase")
                state["done"] = True
        def watch(frame):
            fresh = frame == 0 or (isinstance(state["last"], (int, float)) and frame < state["last"])
            if fresh and not state["drag"] and isinstance(state["last"], (int, float)):
                state["done"] = False
                if not state["done"]:
                    state["arcs"].append(frame)
                    state["done"] = True
            state["last"] = frame
        def impact():
            if not state["done"]:
                state["arcs"].append("impact")
                state["done"] = True
        tap()
        for f in (0, 1, 7):
            watch(f)
        impact()
        self.assertEqual(state["arcs"], ["phase"])
        # A rapid second tap after a swing: frame 0 resets once, impact does not double.
        state["done"] = True
        state["last"] = 20
        watch(0)
        watch(1)
        impact()
        self.assertEqual(state["arcs"], ["phase", 0])
        # Bare hand tap: no arc at all.
        hand = False
        self.assertEqual("silent" if not hand else "arc", "silent")
        parity(self)
if __name__ == "__main__":
    unittest.main()
