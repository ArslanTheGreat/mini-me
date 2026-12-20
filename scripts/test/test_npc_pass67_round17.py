import unittest
from npc_pass67_helpers import deepwell_src, travel_wait_model


class NpcPass67Round17(unittest.TestCase):
    def test_target4_prompt_waits_for_wait_line_then_shows_once(self):
        self.assertIn("Pass 67 target 4", deepwell_src())
        result = travel_wait_model(False)
        self.assertFalse(result["while_wait"])
        self.assertTrue(result["after_wait"])
        self.assertTrue(result["after_second"])
        self.assertEqual(result["shows"], 1)
        self.assertFalse(result["ghost"])


if __name__ == "__main__":
    unittest.main()
