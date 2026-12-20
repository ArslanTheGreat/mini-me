import unittest
from npc_pass66_helpers import talkbox


class NpcPass66Round09(unittest.TestCase):
    def test_target2_fit_includes_deepwell_prompt_hit_candidates_and_clear_check(self):
        src = talkbox()
        for needle in [
            "Pass 66 target 2: the live Deep Well prompt is the fourth widget on a small phone.",
            "local wellPrompt = liveDeepWellPrompt()",
            "local wellHit = type(wellPrompt) == \"table\" and HudLayout.crosses(r, wellPrompt)",
            "bannerHit = bannerHit or travelHit or wellHit",
            "Pass 66 target 2: also try clear bands under and above the live Deep Well prompt.",
            "if type(wellPrompt) == \"table\" then table.insert(candidates, { x = r.x, y = wellPrompt.y - HudLayout.TALK_GAP - r.h, w = r.w, h = r.h }) table.insert(candidates, { x = r.x, y = wellPrompt.y + wellPrompt.h + HudLayout.TALK_GAP, w = r.w, h = r.h }) end",
            "if type(wellPrompt) == \"table\" then clear = clear and not HudLayout.crosses(c, wellPrompt) end",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
