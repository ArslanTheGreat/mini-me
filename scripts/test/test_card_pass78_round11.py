"""Pass 78 round 11: apply refuses a stale current id column and does not write."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_stale_sheet_refused(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            beta, mapd = copy_ids(tmp)
            before = beta.read_bytes(), mapd.read_bytes()
            sheet = filled_sheet(tmp)
            text = read(sheet).replace("| mica | mica.jpg | 90345925998487 |", "| mica | mica.jpg | 111111111111111 |")
            sheet.write_text(text, encoding="utf-8")
            result = run_apply([str(sheet), "--apply", "--beta-ids", str(beta), "--map-ids", str(mapd)])
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("STALE", result.stdout)
            self.assertEqual((beta.read_bytes(), mapd.read_bytes()), before)

if __name__ == "__main__":
    unittest.main(verbosity=2)
