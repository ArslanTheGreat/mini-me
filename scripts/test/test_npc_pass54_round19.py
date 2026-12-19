"""Pass 54 round 19: east NPCs face the cutting row and west NPCs face the plaza row."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        expected = {
            "shopkeeper": (4151, 758), "smith": (4151, 758), "walker_one": (4136, 758),
            "sweeper": (4156, 758), "walker_two": (4044, 798), "sitter": (4069, 798),
        }
        rows = H.looks()
        for ident, want in expected.items():
            self.assertEqual((rows[ident]["look_x"], rows[ident]["look_z"]), want, ident)

if __name__ == "__main__":
    unittest.main()
