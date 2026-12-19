"""NPC pass 48 round 01: every guided step names one real townsperson."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_guidance


class NpcPass48Round01(unittest.TestCase):
    def test_round01_fault(self) -> None:
        check_guidance(**{
            'section': ('local NPC_HINTS = {', 'local NPC_NAMES = {'),
            'needles': (
                'first_seam = { id = "smith", model = "Person_smith", name = "Bram", where = "THE FORGE" }',
                'take_core = { id = "well_keeper", model = "Person_well_keeper", name = "Sedge", where = "THE PLAZA WELL" }',
                'cut_core = { id = "shopkeeper", model = "Person_shopkeeper", name = "Marlow", where = "THE SHOP" }',
                'buy_pick = { id = "shopkeeper", model = "Person_shopkeeper", name = "Marlow", where = "THE SHOP" }',
                'five_seams = { id = "smith", model = "Person_smith", name = "Bram", where = "THE FORGE" }',
                'dark_tier = { id = "well_keeper", model = "Person_well_keeper", name = "Sedge", where = "THE PLAZA WELL" }',
                'first_girl = { id = "well_keeper", model = "Person_well_keeper", name = "Sedge", where = "THE PLAZA WELL" }',
            ),
        })


if __name__ == '__main__':
    unittest.main()
