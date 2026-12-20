import unittest
from npc_pass63_helpers import (
    HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, manifest, read, read_only_files,
)


class NpcPass63Round13(unittest.TestCase):
    def test_guard_covers_every_beta_and_map_copy_with_no_new_duplicate(self):
        recorded = sorted(manifest()["files"].keys())
        self.assertEqual(read_only_files(), recorded)
        self.assertIn(HUD_LAYOUT_BETA, recorded)
        self.assertIn(HUD_LAYOUT_MAP, recorded)
        for path in (HUD_LAYOUT_BETA, HUD_LAYOUT_MAP):
            self.assertNotIn("hintBanner", read(path), path)


if __name__ == "__main__":
    unittest.main()
