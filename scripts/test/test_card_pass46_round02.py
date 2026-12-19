"""Pass 46 round 02: a tapped party edge card is on top, swaps the lead and opens her detail."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror


class T(unittest.TestCase):
    def test_party_edge_card_tap(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        start = src.index("local function drawEdge()")
        block = src[start:src.index("-- ---------------------------------------------------------------- the collection page")]
        first = block.index("local button = Instance.new(\"TextButton\")")
        btn = block[first:block.index("table.insert(edgeCards, slot)", first)]
        for token in ("button.Active = true", "button.ZIndex = 40", "refreshAllNow()", "openDetail(girl)"):
            self.assertIn(token, btn, token)
        self.assertLess(btn.index("refreshAllNow()"), btn.index("openDetail(girl)"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
