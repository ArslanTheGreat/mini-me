import unittest
from npc_pass63_helpers import (
    GUIDANCE_BETA, GUIDANCE_MAP, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, TALKBOX_BETA,
    TALKBOX_MAP, guard_changed, manifest, read, sha256,
)
from npc_pass64_helpers import attrs_for, publish_rect
from npc_pass66_helpers import (
    DEEPWELL_BETA, DEEPWELL_MAP, away_expire, away_return, deepwell_prompt,
    deepwell_src, fit_four, guidance_queue_after_page, pairwise_clear, talkbox,
    travel_line,
)


class NpcPass66Round20(unittest.TestCase):
    def test_pass66_full_contract_hash_guard_and_byte_identical_pairs(self):
        recorded = manifest()["files"]
        self.assertEqual(len(recorded), 26)
        digests = {path: sha256(path) for path in recorded}
        self.assertEqual(guard_changed(digests, recorded), [])
        hud = "ffa0c3ee62ca22f34ba1b8826e7eee3f38bb842017435e178fb2efcf61fa2631"
        guidance = "ca1fdb4e67b23ffed3b489eb670513fbf28f553c021040cdaf664f8ecb80e72e"
        self.assertEqual(recorded[HUD_LAYOUT_BETA], hud)
        self.assertEqual(recorded[HUD_LAYOUT_MAP], hud)
        self.assertEqual(recorded[GUIDANCE_BETA], guidance)
        self.assertEqual(recorded[GUIDANCE_MAP], guidance)
        for left, right in [
            (TALKBOX_BETA, TALKBOX_MAP), (DEEPWELL_BETA, DEEPWELL_MAP),
            (GUIDANCE_BETA, GUIDANCE_MAP), (HUD_LAYOUT_BETA, HUD_LAYOUT_MAP),
        ]:
            self.assertEqual(read(left), read(right), left)
        box = talkbox()
        self.assertIn("Pass 66 target 1", box)
        self.assertIn("Pass 66 target 2", box)
        self.assertIn("Pass 66 target 4", box)
        self.assertIn("Pass 66 target 2", deepwell_src())
        w, h = 320, 568
        banner = publish_rect(w)
        travel = travel_line(w, h)
        well = deepwell_prompt(w, h)
        fitted, gp, _, pub, tl, wp = fit_four(w, h, attrs_for(True, False, True, banner), travel, well)
        self.assertIsNotNone(fitted)
        self.assertTrue(pairwise_clear(fitted, pub, tl, wp, gp))
        before, shown, _ = guidance_queue_after_page(["one", "two", "three"], 15)
        self.assertFalse(before["banner"])
        self.assertEqual(shown, ["one", "two", "three"])
        self.assertFalse(away_return(29)["stuck"])
        expired = away_expire(30)
        self.assertTrue(expired["expired"])
        self.assertTrue(expired["enabled"])
        self.assertFalse(expired["stuck"])


if __name__ == "__main__":
    unittest.main()
