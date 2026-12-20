import unittest
from npc_pass63_helpers import MANIFEST, READ_ONLY_NAMES, manifest, read, sha256


class NpcPass63Round11(unittest.TestCase):
    def test_read_only_hash_manifest_records_all_13_files_and_matches_live(self):
        self.assertTrue((__import__("pathlib").Path(__file__).resolve().parents[2] / MANIFEST).exists())
        data = manifest()
        self.assertEqual(data["algorithm"], "sha256")
        files = data["files"]
        self.assertEqual(len(files), 26)
        names = sorted({path.rsplit("/", 1)[-1].rsplit(".", 1)[0] for path in files})
        self.assertEqual(names, sorted(READ_ONLY_NAMES))
        for path, digest in files.items():
            self.assertEqual(len(digest), 64, path)
            self.assertEqual(sha256(path), digest, path)


if __name__ == "__main__":
    unittest.main()
