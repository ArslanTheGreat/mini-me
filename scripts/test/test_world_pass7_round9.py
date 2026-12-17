"""World pass 7 round 9: VillageReveal must register the card-open listener once, not on every reveal."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VillageReveal.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "VillageReveal.luau"

class T(unittest.TestCase):
    def test_card_open_listener_is_registered_once_outside_show(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            needle = 'playerGui:GetAttributeChangedSignal("HG_RevealCardOpen"):Connect'
            self.assertEqual(s.count(needle), 1, str(p))
            show = s[s.index("local function show(text: string)"):s.index("-- Pass 3 round 12:")]
            self.assertNotIn('GetAttributeChangedSignal("HG_RevealCardOpen")', show, str(p))
            self.assertIn("pendingText", show, str(p))
            self.assertGreater(s.index(needle), s.index("local function show(text: string)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
