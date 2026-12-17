"""World pass 6 round 9: BETA Guidance pick step must show the price like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
class T(unittest.TestCase):
    def test_pick_price_line(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('line = "Buy the Stone Pickaxe in SHOP for 250 Shards + 20 Glimmer.",', s, str(p))
if __name__ == "__main__": unittest.main()
