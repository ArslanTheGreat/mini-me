"""Pass 77 round 3: dry run marks identical destination files SAME and copies nothing."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_dry_run_same_files(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            src = tmp / "source"
            src.mkdir()
            full_folder(src)
            beta, mapd = stage_dests(tmp)
            beta.mkdir(parents=True)
            mapd.mkdir(parents=True)
            for girl in roster_ids():
                name = f"{girl}.jpg"
                (beta / name).write_bytes((src / name).read_bytes())
                (mapd / name).write_bytes((src / name).read_bytes())
            result = run_install([str(src), "--beta-dest", str(beta), "--map-dest", str(mapd)])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("CARD ART INSTALL: DRY RUN OK", result.stdout)
            self.assertNotIn("WOULD COPY", result.stdout)
            self.assertEqual(result.stdout.count("SAME "), 86, result.stdout)

if __name__ == "__main__":
    unittest.main(verbosity=2)
