import unittest
from npc_pass67_helpers import deepwell_src, page_close_order


class NpcPass67Round03(unittest.TestCase):
    def test_target1_card_page_hides_then_shows_once_after_close(self):
        self.assertIn("Pass 67 target 1", deepwell_src())
        result = page_close_order("card")
        self.assertFalse(result["open"])
        self.assertFalse(result["still_hidden"])
        self.assertTrue(result["after_close"])
        self.assertTrue(result["after_second"])
        self.assertEqual(result["shows"], 1)


if __name__ == "__main__":
    unittest.main()
