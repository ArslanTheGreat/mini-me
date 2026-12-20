"""Pass 77 round 7: --force overwrites a different destination file and still installs all 43."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_force_overwrites_and_installs_all(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            src = tmp / "source"
            src.mkdir()
            full_folder(src)
            beta, mapd = stage_dests(tmp)
            beta.mkdir(parents=True)
            (beta / "mica.jpg").write_bytes(b"old different mica bytes")
            result = run_install([str(src), "--apply", "--force", "--beta-dest", str(beta), "--map-dest", str(mapd)])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("OVERWRITE", result.stdout)
            self.assertEqual((beta / "mica.jpg").read_bytes(), (src / "mica.jpg").read_bytes())
            self.assertEqual(len(files_in(beta)), 43)
            self.assertEqual(len(files_in(mapd)), 43)
            self.assertIn("CARD ART INSTALL: OK", result.stdout)

if __name__ == "__main__":
    unittest.main(verbosity=2)
