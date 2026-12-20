import unittest
from npc_pass63_helpers import guard_changed, manifest, sha256
from npc_pass64_helpers import (
    attrs_for, crosses, fit_live, guidancehud, published, publish_rect, talkbox,
)


class NpcPass64Round20(unittest.TestCase):
    def test_pass64_end_to_end_static_contract(self):
        hud = guidancehud()
        box = talkbox()
        for needle in [
            "-- Pass 64 target 1: clear the published rect when no banner is on screen.",
            "-- Pass 64 target 2: publish the shown banner's rect, never a queued hint's stale rect.",
            'gui:SetAttribute("HintBannerActive", false)',
            'gui:SetAttribute("HintBannerActive", true)',
        ]:
            self.assertIn(needle, hud)
        for needle in [
            "-- Pass 64 target 3: read the live rect only and ignore it when GuidanceHud says no banner is up.",
            'local active = guide and guide:GetAttribute("HintBannerActive")',
        ]:
            self.assertIn(needle, box)
        recorded = manifest()["files"]
        digests = {path: sha256(path) for path in recorded}
        self.assertEqual(guard_changed(digests, recorded), [])
        rect = publish_rect(320)
        self.assertIsNone(published(attrs_for(False, False, True, rect)))
        fitted, _, two_row, pub = fit_live(320, 568, attrs_for(True, False, True, rect))
        self.assertTrue(two_row)
        self.assertEqual(pub, rect)
        self.assertFalse(crosses(fitted, rect))


if __name__ == "__main__":
    unittest.main()
