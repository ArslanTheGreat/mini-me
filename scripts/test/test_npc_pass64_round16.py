import hashlib
import shutil
import tempfile
import unittest
from pathlib import Path
from npc_pass63_helpers import ROOT, guard_changed, manifest, sha256
from npc_pass64_helpers import HUD_LAYOUT_BETA, guidancehud


class NpcPass64Round16(unittest.TestCase):
    def test_scratch_copy_of_hudlayout_one_byte_fails_then_restores(self):
        self.assertIn("Pass 64 target 1", guidancehud())
        rel = HUD_LAYOUT_BETA
        recorded = manifest()["files"][rel]
        real_before = sha256(rel)
        with tempfile.TemporaryDirectory() as tmp:
            scratch = Path(tmp) / "HudLayout.luau"
            shutil.copyfile(ROOT / rel, scratch)
            def scratch_digest():
                return hashlib.sha256(scratch.read_bytes()).hexdigest()
            self.assertEqual(guard_changed({rel: scratch_digest()}, {rel: recorded}), [])
            data = bytearray(scratch.read_bytes())
            data[0] ^= 0x01
            scratch.write_bytes(bytes(data))
            self.assertNotEqual(scratch_digest(), recorded)
            self.assertEqual(guard_changed({rel: scratch_digest()}, {rel: recorded}), [rel])
            shutil.copyfile(ROOT / rel, scratch)
            self.assertEqual(scratch_digest(), recorded)
            self.assertEqual(guard_changed({rel: scratch_digest()}, {rel: recorded}), [])
        self.assertEqual(sha256(rel), real_before)
        self.assertEqual(sha256(rel), recorded)


if __name__ == "__main__":
    unittest.main()
