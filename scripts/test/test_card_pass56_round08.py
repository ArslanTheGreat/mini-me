"""Pass 56 round 08: client no-op refreshcompanion stub removed."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_client_no_op_refreshcompanion_stub_removed(self) -> None:
        src = read(CLIENT)
        self.assertNotIn("local function refreshCompanion", src)
        self.assertNotIn("refreshCompanion()", src)
        refresh = between(src, "function refreshAllNow()", "-- Pass 90: the CARDS button is gone")
        self.assertIn("pcall(drawEdge)", refresh)
        self.assertIn("pcall(drawPageNow)", refresh)


if __name__ == "__main__":
    unittest.main(verbosity=2)
