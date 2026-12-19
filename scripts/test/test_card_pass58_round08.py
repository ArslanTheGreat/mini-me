"""Pass 58 round 08: the page clamps the collection scroll after draw so Prism and Rough ends stay valid."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, grid_src, grid_metrics

class T(unittest.TestCase):
    def test_page_clamps_scroll_at_end(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = grid_src(src)
        self.assertIn("clampCollectionScroll()", grid)
        self.assertLess(grid.index("clampCollectionScroll()"), len(grid))
        prism = grid_metrics(2, 296, 6)
        rough = grid_metrics(18, 296, 6)
        self.assertLess(prism["gridH"], 480)
        self.assertGreater(rough["gridH"], 480)

if __name__ == "__main__":
    unittest.main(verbosity=2)
