import unittest
from npc_pass63_helpers import GUIDANCE_BETA, GUIDANCE_MAP, manifest, read, sha256
from npc_pass66_helpers import guidance_queue_after_page, guidancehud, talkbox


class NpcPass66Round14(unittest.TestCase):
    def test_target3_readonly_guidance_and_hud_hashes_stay_and_no_banner_under_page(self):
        self.assertIn("Pass 66 target 4", talkbox())
        recorded = manifest()["files"]
        self.assertEqual(len(recorded), 26)
        for path in recorded:
            self.assertEqual(sha256(path), recorded[path], path)
        self.assertEqual(read(GUIDANCE_BETA), read(GUIDANCE_MAP))
        src = guidancehud()
        self.assertIn("if hintsBlockedNow() then return end", src)
        self.assertIn("clearHintBanner()", src)
        self.assertIn("showNextHint()", src)
        before, shown, snapshots = guidance_queue_after_page(["a", "b", "c"], 40)
        self.assertEqual(before["queue"], ["a", "b", "c"])
        self.assertFalse(before["banner"])
        self.assertEqual(shown, ["a", "b", "c"])
        self.assertEqual([snap[0] for snap in snapshots[:3]], [["a"], ["a", "b"], ["a", "b", "c"]])
        self.assertTrue(all(snap[2] for snap in snapshots[:3]))
        self.assertEqual(snapshots[2][1], [])


if __name__ == "__main__":
    unittest.main()
