"""Pass 77 round 6: a different destination file blocks apply unless --force is given."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_conflict_blocks_everything(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            src = tmp / "source"
            src.mkdir()
            full_folder(src)
            beta, mapd = stage_dests(tmp)
            beta.mkdir(parents=True)
            old = b"old different mica bytes"
            (beta / "mica.jpg").write_bytes(old)
            result = run_install([str(src), "--apply", "--beta-dest", str(beta), "--map-dest", str(mapd)])
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("CONFLICT", result.stdout)
            self.assertIn("--force", result.stdout)
            self.assertEqual((beta / "mica.jpg").read_bytes(), old)
            self.assertEqual(files_in(beta), ["mica.jpg"])
            self.assertEqual(files_in(mapd), [])
            self.assertIn("CARD ART INSTALL: FAIL", result.stdout)
            self.assertIn("nothing written", result.stdout.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
