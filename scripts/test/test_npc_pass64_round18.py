import unittest
from npc_pass63_helpers import HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, manifest, read, sha256
from npc_pass64_helpers import guidancehud


class NpcPass64Round18(unittest.TestCase):
    def test_hash_guard_stays_and_hudlayout_stays_read_only(self):
        self.assertIn("Pass 64 target 1", guidancehud())
        files = manifest()["files"]
        self.assertEqual(len(files), 26)
        for path, digest in files.items():
            self.assertEqual(sha256(path), digest, path)
        hud97 = "ffa0c3ee62ca22f34ba1b8826e7eee3f38bb842017435e178fb2efcf61fa2631"
        self.assertEqual(files[HUD_LAYOUT_BETA], hud97)
        self.assertEqual(files[HUD_LAYOUT_MAP], hud97)
        for path in (HUD_LAYOUT_BETA, HUD_LAYOUT_MAP):
            self.assertNotIn("hintBanner", read(path), path)
            self.assertNotIn("Pass 64", read(path), path)


if __name__ == "__main__":
    unittest.main()
