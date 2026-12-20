import unittest
from npc_pass64_helpers import attrs_for, published, publish_rect, talkbox


class NpcPass64Round06(unittest.TestCase):
    def test_talkbox_ignores_inactive_or_old_rect(self):
        src = talkbox()
        for needle in [
            "-- Pass 64 target 3: read the live rect only and ignore it when GuidanceHud says no banner is up.",
            'local active = guide and guide:GetAttribute("HintBannerActive")',
            "if active == true and type(x) == \"number\"",
            "and w > 0 and h > 0 then",
            "return { x = x, y = y, w = w, h = h }",
        ]:
            self.assertIn(needle, src)
        rect = publish_rect(320)
        self.assertIsNone(published(attrs_for(False, False, True, rect)))
        self.assertIsNone(published(attrs_for(True, True, True, rect)))
        self.assertIsNone(published({"active": True, "x": 0, "y": 0, "w": 0, "h": 0}))
        self.assertEqual(published(attrs_for(True, False, True, rect)), rect)


if __name__ == "__main__":
    unittest.main()
