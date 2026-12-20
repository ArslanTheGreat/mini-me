"""single final summary line with OK or FAIL and matching exit code"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round14(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card75-sum-") as d:
            folder = Path(d)
            full_folder(folder)
            ok = run_checker(d)
            self.assertEqual(ok.returncode, 0)
            lines = [x for x in ok.stdout.splitlines() if x.strip()]
            self.assertEqual(sum("CARD ART CHECK:" in x for x in lines), 1)
            self.assertTrue(lines[-1].startswith("CARD ART CHECK: OK"))
            write_art(folder, "mica", 200, 200)
            bad = run_checker(d)
            self.assertEqual(bad.returncode, 1)
            lines = [x for x in bad.stdout.splitlines() if x.strip()]
            self.assertEqual(sum("CARD ART CHECK:" in x for x in lines), 1)
            self.assertTrue(lines[-1].startswith("CARD ART CHECK: FAIL"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
