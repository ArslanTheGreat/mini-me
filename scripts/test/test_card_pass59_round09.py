"""Pass 59 round 09: old save ids miner and fighter migrate to mica and pippa."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_legacy_ids_migrate(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn('local LEGACY_IDS = { miner = "mica", fighter = "pippa" }', src)
        norm = normalizer_src(src)
        self.assertIn("local mapped = LEGACY_IDS[id] or id", norm)
        self.assertIn("for legacy, target in pairs(LEGACY_IDS) do", norm)
        self.assertIn("if raw[legacy] == true then\n\t\t\tout[target] = true", norm)
        rows = roster_rows()
        self.assertEqual({r["id"] for r in rows}.intersection({"mica", "pippa"}), {"mica", "pippa"})

if __name__ == "__main__":
    unittest.main(verbosity=2)
