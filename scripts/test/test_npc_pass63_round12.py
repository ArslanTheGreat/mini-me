import unittest
from npc_pass63_helpers import guard_changed, manifest, sha256


class NpcPass63Round12(unittest.TestCase):
    def test_guard_fails_on_any_read_only_edit_and_passes_now(self):
        recorded = manifest()["files"]
        digests = {path: sha256(path) for path in recorded}
        self.assertEqual(guard_changed(digests, recorded), [])
        modified = {
            "projects/hidden-gems-beta/src/shared/HudLayout.luau": "0" * 64,
            "projects/hidden-gems/Client/GuidanceHud.luau": "0" * 64,
            "projects/hidden-gems-beta/src/server/Shop.luau": "0" * 64,
        }
        self.assertEqual(guard_changed(digests, recorded, modified), sorted(modified))


if __name__ == "__main__":
    unittest.main()
