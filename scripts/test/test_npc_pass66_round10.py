import unittest
from npc_pass64_helpers import attrs_for, publish_rect
from npc_pass66_helpers import deepwell_prompt, fit_four, live_rect, pairwise_clear, talkbox, travel_line


class NpcPass66Round10(unittest.TestCase):
    def test_target2_each_widget_returns_to_its_own_place_when_widget_closes(self):
        self.assertIn("Pass 66 target 2", talkbox())
        w, h = 360, 640
        attrs = attrs_for(False, False, True, publish_rect(w))
        travel = travel_line(w, h)
        well = deepwell_prompt(w, h)
        with_well, *_ = fit_four(w, h, attrs, travel, well)
        without_well, *_ = fit_four(w, h, attrs, travel, None)
        base, *_ = fit_four(w, h, attrs, None, None)
        self.assertIsNotNone(with_well)
        self.assertIsNotNone(without_well)
        self.assertIsNotNone(base)
        self.assertNotEqual(with_well, base)
        self.assertEqual(without_well, base)
        hidden = live_rect(True, False, "Summon\nDEEP WELL", *well)
        self.assertIsNone(hidden)
        self.assertTrue(pairwise_clear(base, travel))


if __name__ == "__main__":
    unittest.main()
