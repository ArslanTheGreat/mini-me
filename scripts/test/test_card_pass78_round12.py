"""Pass 78 round 12: a failure writing one project rolls back both CardArtIds files."""
from __future__ import annotations
import contextlib, io, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_failure_rolls_back_both(self) -> None:
        mod = load_apply_module()
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            beta, mapd = copy_ids(tmp)
            before = beta.read_bytes(), mapd.read_bytes()
            sheet = filled_sheet(tmp)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = mod.apply_sheet(sheet, apply=True, beta_ids=beta, map_ids=mapd, fail_after=1)
            self.assertEqual(code, 1, out.getvalue())
            self.assertEqual((beta.read_bytes(), mapd.read_bytes()), before)
            self.assertIn("rolled back", out.getvalue().lower())
            leftovers = [p.name for p in tmp.rglob(".card-art-ids-*")]
            self.assertEqual(leftovers, [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
