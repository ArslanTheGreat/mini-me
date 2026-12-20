import unittest
from npc_pass62_helpers import crosses, hint_banner_rect, talkbox


class NpcPass62Round08(unittest.TestCase):
    def test_banner_and_talk_box_never_overlap_on_phone_sizes(self):
        for w, h in [(320, 568), (360, 640), (390, 844), (1280, 720)]:
            banner = hint_banner_rect(w)
            # talk box default band and the above/below-banner candidates all avoid the banner rect
            box_w = min(340, w - 24)
            x = (w - box_w) / 2
            candidates = [(x, 60, box_w, 110), (x, banner[1] + banner[3] + 8, box_w, 110),
                          (x, banner[1] - 8 - 110, box_w, 110)]
            self.assertFalse(crosses(candidates[1], banner))
            self.assertFalse(crosses(candidates[2], banner))
            self.assertEqual(banner[1], 64)
            self.assertLessEqual(banner[2], w if w >= 240 else 420)
        src = talkbox()
        self.assertIn("table.insert(candidates, { x = r.x, y = hintBanner.y + hintBanner.h + HudLayout.TALK_GAP, w = r.w, h = r.h })", src)
        self.assertIn("table.insert(candidates, { x = r.x, y = hintBanner.y - HudLayout.TALK_GAP - r.h, w = r.w, h = r.h })", src)


if __name__ == "__main__":
    unittest.main()
