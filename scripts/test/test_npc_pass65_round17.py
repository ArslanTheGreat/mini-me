import unittest
from npc_pass65_helpers import GUIDANCE_BETA, GUIDANCE_MAP, guidancehud, read


class NpcPass65Round17(unittest.TestCase):
    def test_pass64_contract_stays_and_guidance_pair_matches(self):
        self.assertEqual(read(GUIDANCE_BETA), read(GUIDANCE_MAP))
        src = guidancehud()
        for needle in [
            "Pass 65 target 3",
            "-- Pass 64 target 1: clear the published rect when no banner is on screen.",
            "-- Pass 64 target 2: publish the shown banner's rect, never a queued hint's stale rect.",
            "publishHintBanner(hintBannerRect or bannerRectNow())",
            "clearHintBanner() showNextHint()",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
