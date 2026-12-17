"""Pickaxe feel pass 5 round 18: death and respawn reset hit rate limit and slash slot (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round18LifeCleanup(unittest.TestCase):
    def test_clear_look_resets_rate_limit_and_slash_slot(self):
        c = code(JCLIENT)
        look = c[c.index("local function clearLook()"):c.index("local function pickNow()")]
        self.assertIn("state.nextSlash = 0", look)
        self.assertIn("table.clear(impactTimes)", look)
        self.assertLess(look.index("state.lastHitClock = nil"), look.index("table.clear(impactTimes)"))
        self.assertIn("clearLook()", c[c.index("player.CharacterAdded:Connect"):])
if __name__ == "__main__":
    unittest.main()
