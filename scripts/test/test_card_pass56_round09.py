"""Pass 56 round 09: client dead shoulder state and bob removed."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_client_dead_shoulder_state_and_bob_removed(self) -> None:
        src = read(CLIENT)
        self.assertNotIn("local shoulder = nil", src)
        self.assertNotIn("shoulder = nil", src)
        self.assertNotIn("shoulder.StudsOffset", src)
        self.assertNotIn("gentle bob on the shoulder", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
