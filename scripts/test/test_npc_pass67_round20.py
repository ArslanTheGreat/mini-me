import unittest
from npc_pass63_helpers import (
    GUIDANCE_BETA, GUIDANCE_MAP, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, TALKBOX_BETA,
    TALKBOX_MAP, guard_changed, manifest, read, sha256,
)
from npc_pass66_helpers import DEEPWELL_BETA, DEEPWELL_MAP, deepwell_src
from npc_pass67_helpers import (
    PASS67_MARKERS, arbitration_model, deepwell_prompt, page_close_order,
    plan_rects_320, tap_model, travel_wait_model,
)
from npc_pass63_helpers import crosses


class NpcPass67Round20(unittest.TestCase):
    def test_pass67_full_contract_hash_guard_and_byte_identical_pairs(self):
        recorded = manifest()["files"]
        self.assertEqual(len(recorded), 26)
        self.assertEqual(len(set(path.rsplit("/", 1)[-1].rsplit(".", 1)[0] for path in recorded)), 13)
        digests = {path: sha256(path) for path in recorded}
        self.assertEqual(guard_changed(digests, recorded), [])
        hud = "ffa0c3ee62ca22f34ba1b8826e7eee3f38bb842017435e178fb2efcf61fa2631"
        guidance = "ca1fdb4e67b23ffed3b489eb670513fbf28f553c021040cdaf664f8ecb80e72e"
        self.assertEqual(recorded[HUD_LAYOUT_BETA], hud)
        self.assertEqual(recorded[HUD_LAYOUT_MAP], hud)
        self.assertEqual(recorded[GUIDANCE_BETA], guidance)
        self.assertEqual(recorded[GUIDANCE_MAP], guidance)
        for left, right in [
            (DEEPWELL_BETA, DEEPWELL_MAP), (TALKBOX_BETA, TALKBOX_MAP),
            (GUIDANCE_BETA, GUIDANCE_MAP), (HUD_LAYOUT_BETA, HUD_LAYOUT_MAP),
        ]:
            self.assertEqual(read(left), read(right), left)
        src = deepwell_src()
        for marker in PASS67_MARKERS:
            self.assertIn(marker, src)
        for kind in ("card", "shop", "outfitters"):
            result = page_close_order(kind)
            self.assertFalse(result["open"])
            self.assertTrue(result["after_close"])
            self.assertEqual(result["shows"], 1)
        npc_near = arbitration_model(8.0, 4.0)
        well_near = arbitration_model(4.0, 8.0)
        self.assertEqual(npc_near["shown"], 1)
        self.assertEqual(well_near["shown"], 1)
        self.assertEqual(travel_wait_model(False)["shows"], 1)
        self.assertFalse(travel_wait_model(True)["after_line_clear"])
        button = deepwell_prompt(320, 568)
        plan = plan_rects_320()
        self.assertFalse(crosses(button, plan["stick"]))
        self.assertFalse(crosses(button, plan["jump"]))
        self.assertTrue(tap_model(320, 568, 318, 130, True)["reaches_camera"])


if __name__ == "__main__":
    unittest.main()
