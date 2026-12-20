"""Pass 77 round 9: apply is safe to run twice; identical files are SAME and no temp files stay."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_second_apply_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            src = tmp / "source"
            src.mkdir()
            full_folder(src)
            beta, mapd = stage_dests(tmp)
            first = run_install([str(src), "--apply", "--beta-dest", str(beta), "--map-dest", str(mapd)])
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
            before = {name: (beta / name).read_bytes() for name in files_in(beta)}
            second = run_install([str(src), "--apply", "--beta-dest", str(beta), "--map-dest", str(mapd)])
            self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
            self.assertIn("CARD ART INSTALL: OK", second.stdout)
            self.assertEqual(second.stdout.count("SAME "), 86, second.stdout)
            self.assertNotIn("COPY ", second.stdout.replace("WOULD COPY", ""))
            self.assertEqual(before, {name: (beta / name).read_bytes() for name in files_in(beta)})
            leftovers = [p.name for p in tmp.rglob("*") if p.name.startswith(".card-art-install")]
            self.assertEqual(leftovers, [], leftovers)

if __name__ == "__main__":
    unittest.main(verbosity=2)
