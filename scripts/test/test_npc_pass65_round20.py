import unittest
from npc_pass65_helpers import (
    GUIDANCE_BETA, GUIDANCE_MAP, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, TALKBOX_BETA,
    TALKBOX_MAP, attrs_for, fit_live_travel, guidance_after_close, manifest,
    pairwise_clear, publish_rect, read, sha256, talkbox, travel_line, teleport_prompt_cycle,
)
from npc_pass63_helpers import guard_changed


class NpcPass65Round20(unittest.TestCase):
    def test_pass65_full_contract_and_hash_guard(self):
        recorded = manifest()["files"]
        self.assertEqual(len(recorded), 26)
        digests = {path: sha256(path) for path in recorded}
        self.assertEqual(guard_changed(digests, recorded), [])
        hud97 = "ffa0c3ee62ca22f34ba1b8826e7eee3f38bb842017435e178fb2efcf61fa2631"
        self.assertEqual(recorded[HUD_LAYOUT_BETA], hud97)
        self.assertEqual(recorded[HUD_LAYOUT_MAP], hud97)
        for left, right in [
            (TALKBOX_BETA, TALKBOX_MAP), (GUIDANCE_BETA, GUIDANCE_MAP),
            (HUD_LAYOUT_BETA, HUD_LAYOUT_MAP),
        ]:
            self.assertEqual(read(left), read(right), left)
        box = talkbox()
        self.assertIn("Pass 65 target 1", box)
        self.assertIn("Pass 65 target 4", box)
        self.assertIn("Pass 65 target 3", read(GUIDANCE_BETA))
        for w, h in [(320, 568), (360, 640)]:
            banner = publish_rect(w)
            travel = travel_line(w, h)
            fitted, gp, two_row, pub, tl = fit_live_travel(w, h, attrs_for(True, False, True, banner), travel)
            self.assertIsNotNone(fitted)
            self.assertTrue(pairwise_clear(fitted, pub, tl, gp))
            after, _, _, _, _ = fit_live_travel(w, h, attrs_for(True, False, True, banner), None)
            self.assertEqual(fitted, after)
        self.assertEqual(guidance_after_close(["a", "b"])[0], ["a", "b"])
        result = teleport_prompt_cycle(True)
        self.assertTrue(result["talkable_on_return"])
        self.assertEqual(result["opens"], 2)
        self.assertFalse(result["ghost"])


if __name__ == "__main__":
    unittest.main()
