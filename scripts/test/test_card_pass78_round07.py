"""Pass 78 round 7: a blank id for a missing girl is refused and nothing is written."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_blank_refused(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            beta, mapd = copy_ids(tmp)
            before = beta.read_bytes(), mapd.read_bytes()
            sheet = filled_sheet(tmp, leave_blank=missing_girls()[0])
            result = run_apply([str(sheet), "--apply", "--beta-ids", str(beta), "--map-ids", str(mapd)])
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("BLANK", result.stdout)
            self.assertIn("CARD ART IDS APPLY: FAIL", result.stdout)
            self.assertIn("nothing written", result.stdout.lower())
            self.assertEqual((beta.read_bytes(), mapd.read_bytes()), before)

if __name__ == "__main__":
    unittest.main(verbosity=2)
