"""Pass 46 round 09: collection scroll stops at top and bottom and stays enabled on touch."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror


class T(unittest.TestCase):
    def test_collection_scroll_stops_at_ends(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = src[src.index("scroll = Instance.new(\"ScrollingFrame\")"):src.index("scrollRim = Instance.new(\"UIStroke\")")]
        for token in (
            "scroll.ScrollingEnabled = true",
            "scroll.ScrollingDirection = Enum.ScrollingDirection.Y",
            "scroll.ElasticBehavior = Enum.ElasticBehavior.Never",
            "scroll.ScrollBarThickness = 4",
        ):
            self.assertIn(token, block, token)
        layout = src[src.index("local function layoutFilters()"):src.index("local boundCamera = nil")]
        self.assertIn("CardArt.scrollClamp(cur, limit, viewH)", layout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
