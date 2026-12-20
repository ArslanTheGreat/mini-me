import unittest
from npc_pass67_helpers import deepwell_src, page_close_order, page_open_model


class NpcPass67Round05(unittest.TestCase):
    def test_target1_outfitters_hides_then_shows_once_only_if_in_range(self):
        self.assertIn("Pass 67 target 1", deepwell_src())
        self.assertTrue(page_open_model("outfitters", edge="Gear"))
        self.assertTrue(page_open_model("outfitters", fieldbag=True))
        result = page_close_order("outfitters")
        self.assertFalse(result["open"])
        self.assertTrue(result["after_close"])
        self.assertEqual(result["shows"], 1)
        away = page_close_order("outfitters", in_range_at_close=False)
        self.assertFalse(away["after_close"])
        self.assertFalse(away["after_second"])
        self.assertEqual(away["shows"], 0)


if __name__ == "__main__":
    unittest.main()
