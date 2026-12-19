"""Pass 59 round 10: an old array-shaped met list migrates to the keyed map and drops unknown ids."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_array_met_migrates(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        norm = normalizer_src(src)
        self.assertIn("for _, value in ipairs(raw) do", norm)
        self.assertIn("local id = knownCardId(value)", norm)
        self.assertIn("out[id] = true", norm)
        rows = roster_rows()
        known = {r["id"] for r in rows}
        self.assertEqual([i for i in ("sable", "orla", "ghost") if i in known], ["sable", "orla"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
