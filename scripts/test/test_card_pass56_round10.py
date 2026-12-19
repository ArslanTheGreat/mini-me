"""Pass 56 round 10: client unused close pad locals removed and helpers called."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_client_unused_close_pad_locals_removed_and_helpers_called(self) -> None:
        src = read(CLIENT)
        self.assertNotIn("local pageClosePad", src)
        self.assertNotIn("local detailClosePad", src)
        self.assertIn("addClosePad(page, pageClose, 33", src)
        self.assertIn("addClosePad(detailPanel, detailClose, 40", src)
        for path in FILES:
            self.assertEqual(uncalled_helpers(read(path)), [], path.name + " has an uncalled local helper")


if __name__ == "__main__":
    unittest.main(verbosity=2)
