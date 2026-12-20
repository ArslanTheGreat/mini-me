"""Pass 78 round 8: duplicate new id or duplicate of an existing id is refused."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_duplicates_refused(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            beta, mapd = copy_ids(tmp)
            before = beta.read_bytes(), mapd.read_bytes()
            mg = missing_girls()
            sheet = filled_sheet(tmp, duplicate=(mg[0], mg[1]))
            result = run_apply([str(sheet), "--apply", "--beta-ids", str(beta), "--map-ids", str(mapd)])
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("DUPLICATE", result.stdout)
            self.assertEqual((beta.read_bytes(), mapd.read_bytes()), before)
            existing = parse_ids(beta)
            sheet2 = filled_sheet(tmp, values={g: str(920000000000000 + i) for i, g in enumerate(mg)} | {mg[0]: existing["mica"]})
            result2 = run_apply([str(sheet2), "--apply", "--beta-ids", str(beta), "--map-ids", str(mapd)])
            self.assertEqual(result2.returncode, 1, result2.stdout + result2.stderr)
            self.assertIn("DUPLICATE", result2.stdout)
            self.assertEqual((beta.read_bytes(), mapd.read_bytes()), before)

if __name__ == "__main__":
    unittest.main(verbosity=2)
