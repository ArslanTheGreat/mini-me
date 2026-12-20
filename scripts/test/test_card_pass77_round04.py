"""Pass 77 round 4: a folder that fails the check cannot install anything."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_bad_source_fails_before_copy(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            src = tmp / "source"
            src.mkdir()
            full_folder(src)
            (src / "mica.jpg").unlink()
            beta, mapd = stage_dests(tmp)
            result = run_install([str(src), "--apply", "--beta-dest", str(beta), "--map-dest", str(mapd)])
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("MISSING mica.jpg", result.stdout)
            self.assertIn("CARD ART CHECK: FAIL", result.stdout)
            self.assertIn("CARD ART INSTALL: FAIL", result.stdout)
            self.assertIn("nothing written", result.stdout.lower())
            self.assertEqual(files_in(beta), [])
            self.assertEqual(files_in(mapd), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
