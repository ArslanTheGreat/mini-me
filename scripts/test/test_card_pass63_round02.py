"""Pass 63 round 02: all 43 art paths are canonical, unique and safe."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_art_paths_are_canonical(self) -> None:
        src = read(ROSTER)
        helper = between(src, "function Roster.artPathFor(id)", "-- where she stands")
        for token in ('type(id) ~= "string"', '^[a-z0-9_]+$', 'return ""'):
            self.assertIn(token, helper)
        rows = roster_rows()
        paths = [f"assets/card-art/{r['id']}.jpg" for r in rows]
        self.assertEqual(len(paths), 43)
        self.assertEqual(len(set(paths)), 43)
        for r, p in zip(rows, paths):
            self.assertRegex(r["id"], r"^[a-z0-9_]+$")
            self.assertTrue(p.startswith("assets/card-art/") and p.endswith(".jpg"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
