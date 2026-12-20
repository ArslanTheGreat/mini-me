"""Pass 78 round 16: coverage checker fails on a duplicate or invalid id and on differing project copies."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_bad_ids_fail(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            beta, mapd = copy_ids(tmp)
            text = read(beta).replace('mica = "90345925998487"', 'mica = "92831939000831"')
            beta.write_text(text, encoding="utf-8")
            mapd.write_text(text, encoding="utf-8")
            result = run_cover(["--beta-ids", str(beta), "--map-ids", str(mapd)])
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("DUPLICATE", result.stdout)
            # differing copies fail even with no duplicate
            beta.write_text(read(BETA_IDS).replace('mica = "90345925998487"', 'mica = "90345925998487", extra = "1"'), encoding="utf-8")
            mapd.write_text(read(MAP_IDS), encoding="utf-8")
            result2 = run_cover(["--beta-ids", str(beta), "--map-ids", str(mapd)])
            self.assertEqual(result2.returncode, 1, result2.stdout + result2.stderr)

if __name__ == "__main__":
    unittest.main(verbosity=2)
