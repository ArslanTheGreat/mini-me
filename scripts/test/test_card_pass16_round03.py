"""Pass 16 round 3: bold 3 px rank colour bar under the card face name."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round03(unittest.TestCase):
    def test_name_bar(self) -> None:
        check_pin(
            self, "Name bar",
            '\tlocal nameBar = frame(root, "Name bar", UDim2.fromOffset(8, 33), UDim2.fromOffset(80, 3), rank.colour)\n'
            '\tnameBar.BackgroundTransparency = 0.4\n'
            '\tnameBar.ZIndex = 3',
            'titleAccent.ZIndex = 2', '-- 2. the art window',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
