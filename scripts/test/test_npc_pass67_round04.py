import unittest
from npc_pass67_helpers import deepwell_src, page_close_order, page_open_model


class NpcPass67Round04(unittest.TestCase):
    def test_target1_shop_hides_then_shows_once_after_close(self):
        self.assertIn("Pass 67 target 1", deepwell_src())
        self.assertTrue(page_open_model("shop", edge="SHOP"))
        self.assertTrue(page_open_model("shop", edge="Gear"))
        self.assertTrue(page_open_model("shop", fieldbag=True))
        result = page_close_order("shop")
        self.assertFalse(result["open"])
        self.assertFalse(result["still_hidden"])
        self.assertTrue(result["after_close"])
        self.assertEqual(result["shows"], 1)


if __name__ == "__main__":
    unittest.main()
