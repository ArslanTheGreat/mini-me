"""Pass 78 round 10: apply writes all 21 ids into both CardArtIds copies and re-runs coverage."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_apply_both_and_cover(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            beta, mapd = copy_ids(tmp)
            sheet = filled_sheet(tmp)
            result = run_apply([str(sheet), "--apply", "--beta-ids", str(beta), "--map-ids", str(mapd)])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("CARD ART IDS APPLY: OK", result.stdout)
            self.assertIn("CARD ART IDS CHECK: OK - 43/43", result.stdout)
            self.assertEqual(result.stdout.count("SET "), 21, result.stdout)
            b, m = parse_ids(beta), parse_ids(mapd)
            self.assertEqual(len(b), 43)
            self.assertEqual(b, m)
            self.assertEqual(beta.read_bytes(), mapd.read_bytes())
            for girl in missing_girls():
                self.assertRegex(b[girl], r"^9100000000000\d\d$")
            self.assertEqual(b["mica"], parse_ids(BETA_IDS)["mica"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
