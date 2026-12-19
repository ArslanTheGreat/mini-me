"""Pass 46 round 04: visible card layers sink taps so they do not reach the world or board behind."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror


class T(unittest.TestCase):
    def test_tap_sink_layers(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        for token in (
            "page.Active = true",
            "detail.Active = true",
            "detail.Modal = true",
            "detailPanel.Active = true",
            "detailPanel.Modal = true",
            "cinema.Active = true",
            "cinema.Modal = true",
        ):
            self.assertIn(token, src, token)
        detail = src[src.index("detail = Instance.new(\"TextButton\")"):src.index("detailPanel = Instance.new(\"TextButton\")")]
        self.assertIn("detail.Modal = true", detail)
        self.assertIn("detail.Active = true", detail)


if __name__ == "__main__":
    unittest.main(verbosity=2)
