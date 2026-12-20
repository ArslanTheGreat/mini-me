"""Pass 77 round 5: apply copies all 43 files into both real folders and re-runs the check."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_apply_copies_all_both_and_rechecks(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            src = tmp / "source"
            src.mkdir()
            full_folder(src)
            beta, mapd = stage_dests(tmp)
            result = run_install([str(src), "--apply", "--beta-dest", str(beta), "--map-dest", str(mapd)])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(files_in(beta), sorted(f"{g}.jpg" for g in roster_ids()))
            self.assertEqual(files_in(mapd), sorted(f"{g}.jpg" for g in roster_ids()))
            for girl in roster_ids():
                name = f"{girl}.jpg"
                self.assertEqual((beta / name).read_bytes(), (src / name).read_bytes())
                self.assertEqual((mapd / name).read_bytes(), (src / name).read_bytes())
            self.assertIn("CARD ART INSTALL: OK", result.stdout)
            self.assertGreaterEqual(result.stdout.count("CARD ART CHECK: OK - 43/43 files ready"), 3, result.stdout)

if __name__ == "__main__":
    unittest.main(verbosity=2)
