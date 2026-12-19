"""Pass 56 round 11: client waitforremotes requires all four remotes."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_client_waitforremotes_requires_all_four_remotes(self) -> None:
        src = read(CLIENT)
        block = between(src, "local function waitForRemotes", "local remotes = waitForRemotes")
        for name in ("State", "SetParty", "Changed", "Reveal"):
            self.assertIn(f'FindFirstChild("{name}")', block, name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
