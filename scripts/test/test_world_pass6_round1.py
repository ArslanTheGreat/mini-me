"""World pass 6 round 1: VillageReveal copies realign with local function show and keep the card-open guard."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VillageReveal.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "VillageReveal.luau"
class T(unittest.TestCase):
    def test_show_guard_and_realign(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local function show(text: string)", s, str(p))
            self.assertIn('if type(text) ~= "string" then return end', s, str(p))
            self.assertIn('HG_RevealCardOpen', s, str(p))
            self.assertIn('pendingText', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))
if __name__ == "__main__": unittest.main()
