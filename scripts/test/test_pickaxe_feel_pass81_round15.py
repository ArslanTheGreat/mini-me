"""Pickaxe feel pass 81 round 15: idle combo phase clears frame, wall and look timing memory (TEST ONLY)."""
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
class PickaxeFeelPass81Round15Test(unittest.TestCase):
    def test_round_15_phase_idle_clears_timing(self):
        c = code(CLIENT)
        start = c.index('character:GetAttributeChangedSignal("HG_ComboPhase")')
        ph = c[start:c.index("for _, child in ipairs(character:GetChildren()) do", start)]
        self.assertIn('if state.lastComboPhase ~= "active" then', ph)
        idle = ph[ph.index("else", ph.index('if phase == "active" then')):]
        for line in ("state.swingSlashDone = false", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.impactFrame = nil", "state.slashFrame = nil"):
            self.assertIn(line, idle)
        self.assertIn("state.lastComboPhase = phase", ph)
        self.assertLess(ph.index("state.slashFrame = nil"), ph.index("state.lastComboPhase = phase"))
        # Active to active never fires a second arc; idle clears the memory.
        state = {"lastComboPhase": None, "done": False, "last": None, "arcs": 0}
        def phase(p):
            if p == "active":
                if state["lastComboPhase"] != "active":
                    state["arcs"] += 1
                    state["done"] = True
            else:
                state["done"] = False
                state["last"] = None
            state["lastComboPhase"] = p
        phase("active")
        phase("active")
        self.assertEqual(state["arcs"], 1)
        phase("idle")
        self.assertFalse(state["done"])
        self.assertIsNone(state["last"])
        phase("active")
        self.assertEqual(state["arcs"], 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
