"""Pass 54 round 13: Guidance take_core Sedge hint points at the plaza well."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("Guidance"):
            s = H.text(p)
            self.assertIn('take_core = { id = "well_keeper", model = "Person_well_keeper", name = "Sedge", where = "THE PLAZA WELL" }', s, p)

if __name__ == "__main__":
    unittest.main()
