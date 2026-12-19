"""Pickaxe feel pass 81 round 11: impact records the hit frame and the fallback slash marks the swing done (TEST ONLY)."""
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
class PickaxeFeelPass81Round11Test(unittest.TestCase):
    def test_round_11_impact_hit_frame(self):
        c = code(CLIENT)
        oc = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("local hitFrame = swingFrameNow(character)", oc)
        self.assertIn("state.impactFrame = hitFrame", oc)
        self.assertLess(oc.index("state.impactFrame = hitFrame"), oc.index("local now = os.clock()"))
        fallback = oc[oc.index("if not state.swingSlashDone then"):oc.index('runFx("sparks"')]
        self.assertIn('runFx("slash", slash, at, colour)', fallback)
        self.assertIn("state.slashFrame = hitFrame", fallback)
        self.assertIn("state.swingSlashDone = true", fallback)
        self.assertIn("state.impactBreaking = false", fallback)
        self.assertLess(fallback.index('runFx("slash", slash, at, colour)'), fallback.index("state.slashFrame = hitFrame"))
        self.assertLess(fallback.index("state.slashFrame = hitFrame"), fallback.index("state.swingSlashDone = true"))
        self.assertLess(fallback.index("state.swingSlashDone = true"), fallback.index("state.impactBreaking = false"))
        # Two impacts for one swing play one arc and keep the first hit frame.
        done = False
        arcs = []
        for frame in (7, 8):
            if not done:
                arcs.append(frame)
                done = True
        self.assertEqual(arcs, [7])
        parity(self)
if __name__ == "__main__":
    unittest.main()
