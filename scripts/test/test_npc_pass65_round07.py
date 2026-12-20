import unittest
from npc_pass65_helpers import attrs_for, published, publish_rect, talkbox


class NpcPass65Round07(unittest.TestCase):
    def test_talkbox_uses_live_rects_only_no_hud_geometry_fallback(self):
        src = talkbox()
        self.assertNotIn("HudLayout.hintBanner", src)
        self.assertNotIn("HudLayout.guidePanel(vp).w", src)
        self.assertIn("local pos = label.AbsolutePosition local size = label.AbsoluteSize", src)
        self.assertIn("if w <= 0 or h <= 0 then return nil end", src)
        self.assertIsNone(published(attrs_for(True, False, True, publish_rect(320)) if False else attrs_for(False, True, True, publish_rect(320))))
        self.assertEqual(published(attrs_for(True, False, True, publish_rect(320))), publish_rect(320))
        self.assertIn("-- Pass 65 target 1: read the live travel wait line rect so the talk box never sits on it.", src)


if __name__ == "__main__":
    unittest.main()
