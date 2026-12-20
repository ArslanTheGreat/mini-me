"""Pass 78 round 6: dry run with a filled sheet prints the 21 planned ids and writes nothing."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_dry_run_plan_no_write(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            beta, mapd = copy_ids(tmp)
            before = beta.read_bytes(), mapd.read_bytes()
            sheet = filled_sheet(tmp)
            result = run_apply([str(sheet), "--beta-ids", str(beta), "--map-ids", str(mapd)])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("DRY RUN", result.stdout)
            self.assertIn("CARD ART IDS APPLY: DRY RUN OK", result.stdout)
            self.assertEqual(result.stdout.count("WOULD SET"), 21, result.stdout)
            self.assertIn("SAME ", result.stdout)
            self.assertEqual((beta.read_bytes(), mapd.read_bytes()), before)

if __name__ == "__main__":
    unittest.main(verbosity=2)
