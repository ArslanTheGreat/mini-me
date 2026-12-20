"""Pass 77 round 2: default dry run prints exactly what it would copy and writes nothing."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_default_dry_run_prints_plan_and_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            src = tmp / "source"
            src.mkdir()
            full_folder(src)
            beta, mapd = stage_dests(tmp)
            result = run_install([str(src), "--beta-dest", str(beta), "--map-dest", str(mapd)])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("CARD ART CHECK: OK - 43/43 files ready", result.stdout)
            self.assertIn("DRY RUN", result.stdout)
            self.assertIn("CARD ART INSTALL: DRY RUN OK", result.stdout)
            self.assertEqual(result.stdout.count("WOULD COPY"), 86, result.stdout)
            for girl in roster_ids():
                self.assertIn(f"WOULD COPY {src / (girl + '.jpg')} -> {beta / (girl + '.jpg')}", result.stdout)
                self.assertIn(f"WOULD COPY {src / (girl + '.jpg')} -> {mapd / (girl + '.jpg')}", result.stdout)
            self.assertEqual(files_in(beta), [])
            self.assertEqual(files_in(mapd), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
