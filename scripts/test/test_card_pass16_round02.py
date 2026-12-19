"""Pass 16 round 2: bold stone title edge tab beside the card face name."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round02(unittest.TestCase):
    def test_title_edge(self) -> None:
        check_pin(
            self, "Title edge",
            '\tlocal titleEdge = frame(root, "Title edge", UDim2.fromOffset(7, 9), UDim2.fromOffset(3, 26), Color3.fromRGB(186, 176, 158))\n'
            '\ttitleEdge.BackgroundTransparency = 0.25\n'
            '\ttitleEdge.ZIndex = 3',
            'titleAccent.ZIndex = 2', '-- 2. the art window',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
