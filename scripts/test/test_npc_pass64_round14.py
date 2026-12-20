import unittest
from npc_pass64_helpers import attrs_for, crosses, fit_live, publish_rect


class NpcPass64Round14(unittest.TestCase):
    def test_inactive_old_rect_is_not_avoided(self):
        w, h = 320, 568
        old_rect = publish_rect(w)
        inactive = attrs_for(False, False, True, old_rect)
        active = attrs_for(True, False, True, old_rect)
        fit_inactive, _, _, pub_inactive = fit_live(w, h, inactive)
        fit_active, _, _, pub_active = fit_live(w, h, active)
        self.assertIsNone(pub_inactive)
        self.assertEqual(pub_active, old_rect)
        self.assertIsNotNone(fit_inactive)
        self.assertIsNotNone(fit_active)
        self.assertNotEqual(fit_inactive, fit_active)
        self.assertTrue(crosses(fit_inactive, old_rect))
        self.assertFalse(crosses(fit_active, old_rect))
        from npc_pass64_helpers import talkbox
        self.assertIn("-- Pass 64 target 3: read the live rect only and ignore it when GuidanceHud says no banner is up.", talkbox())


if __name__ == "__main__":
    unittest.main()
