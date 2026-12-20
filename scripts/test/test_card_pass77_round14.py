"""Pass 77 round 14: lane status prints whether the 43 art files are present in both folders."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_status_art_files_line(self) -> None:
        mod = load_status_module()
        self.assertTrue(hasattr(mod, "art_files_line"), "card_lane_status must expose art_files_line")
        result = run_status()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        lines = [l for l in result.stdout.splitlines() if l.startswith("ART FILES:")]
        self.assertEqual(len(lines), 1, result.stdout)
        self.assertIn("/43", lines[0])
        self.assertIn("present", lines[0].lower())
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            beta, mapd = tmp / "beta", tmp / "map"
            beta.mkdir(); mapd.mkdir()
            line = mod.art_files_line(beta_dest=beta, map_dest=mapd)
            self.assertIn("0/43", line)
            self.assertIn("NOT present yet", line)
            for folder in (beta, mapd):
                for girl in roster_ids():
                    (folder / f"{girl}.jpg").write_bytes(b"x")
            line = mod.art_files_line(beta_dest=beta, map_dest=mapd)
            self.assertIn("43/43", line)
            self.assertNotIn("NOT present yet", line)

if __name__ == "__main__":
    unittest.main(verbosity=2)
