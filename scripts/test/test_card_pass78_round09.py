"""Pass 78 round 9: non-digit ids such as a full rbxassetid URL are refused."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_invalid_id_refused(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            beta, mapd = copy_ids(tmp)
            before = beta.read_bytes(), mapd.read_bytes()
            mg = missing_girls()
            sheet = filled_sheet(tmp, invalid=(mg[0], "rbxassetid://123456"))
            result = run_apply([str(sheet), "--apply", "--beta-ids", str(beta), "--map-ids", str(mapd)])
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("INVALID", result.stdout)
            self.assertEqual((beta.read_bytes(), mapd.read_bytes()), before)
            sheet2 = filled_sheet(tmp, invalid=(mg[0], "0"))
            result2 = run_apply([str(sheet2), "--apply", "--beta-ids", str(beta), "--map-ids", str(mapd)])
            self.assertEqual(result2.returncode, 1, result2.stdout + result2.stderr)

if __name__ == "__main__":
    unittest.main(verbosity=2)
