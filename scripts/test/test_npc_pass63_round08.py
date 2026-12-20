import unittest
from npc_pass63_helpers import (
    GUIDANCE_BETA, GUIDANCE_MAP, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP,
    TALKBOX_BETA, TALKBOX_MAP, read,
)


class NpcPass63Round08(unittest.TestCase):
    def test_beta_and_map_copies_stay_byte_identical(self):
        for left, right in [
            (GUIDANCE_BETA, GUIDANCE_MAP),
            (TALKBOX_BETA, TALKBOX_MAP),
            (HUD_LAYOUT_BETA, HUD_LAYOUT_MAP),
        ]:
            self.assertEqual(read(left), read(right), left)
        for path in (GUIDANCE_BETA, GUIDANCE_MAP, TALKBOX_BETA, TALKBOX_MAP, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP):
            self.assertNotIn("HudLayout.hintBanner", read(path), path)


if __name__ == "__main__":
    unittest.main()
