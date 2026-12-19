"""Pass 56 round 12: companions default party is starter mica."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import re
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_companions_default_party_is_starter_mica(self) -> None:
        comp = read(COMP)
        server = read(SERVER)
        starter = re.search(r'local STARTER = "([^"]+)"', server).group(1)
        m = re.search(r'local state = \{ girls = \{\}, party = \{ "([^"]+)" \} \}', comp)
        self.assertIsNotNone(m)
        self.assertEqual(m.group(1), starter)
        self.assertEqual(starter, "mica")


if __name__ == "__main__":
    unittest.main(verbosity=2)
