import unittest
from npc_pass67_helpers import deepwell_src, travel_wait_model


class NpcPass67Round18(unittest.TestCase):
    def test_target4_travel_away_mid_wait_stops_clean_no_ghost_prompt(self):
        src = deepwell_src()
        for needle in [
            "if not parent and selectedWellPrompt == prompt then selectWellPrompt(nil) end",
            "if not prompt.Enabled and selectedWellPrompt == prompt then selectWellPrompt(nil) end",
            "if not alive then selectedWellPrompt = nil end",
        ]:
            self.assertIn(needle, src)
        result = travel_wait_model(True)
        self.assertFalse(result["while_wait"])
        self.assertFalse(result["after_line_clear"])
        self.assertEqual(result["shows"], 0)
        self.assertFalse(result["ghost"])


if __name__ == "__main__":
    unittest.main()
