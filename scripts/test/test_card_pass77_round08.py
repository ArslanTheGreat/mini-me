"""Pass 77 round 8: a failure in the middle of apply rolls every folder back; no half install."""
from __future__ import annotations
import contextlib, io, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_mid_commit_failure_rolls_back_all(self) -> None:
        mod = load_install_module()
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            src = tmp / "source"
            src.mkdir()
            full_folder(src)
            beta, mapd = stage_dests(tmp)
            beta.mkdir(parents=True)
            mapd.mkdir(parents=True)
            keep = beta / "sable.jpg"
            original = b"keep this old sable"
            keep.write_bytes(original)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = mod.install(src, apply=True, force=True, beta_dest=beta, map_dest=mapd, fail_after=5)
            self.assertEqual(code, 1, out.getvalue())
            self.assertEqual(keep.read_bytes(), original)
            self.assertEqual(files_in(beta), ["sable.jpg"], out.getvalue())
            self.assertEqual(files_in(mapd), [], out.getvalue())
            self.assertNotIn("CARD ART INSTALL: OK", out.getvalue())
            self.assertIn("rolled back", out.getvalue().lower())
            leftovers = [p.name for p in tmp.rglob("*") if p.name.startswith(".card-art-install")]
            self.assertEqual(leftovers, [], leftovers)

if __name__ == "__main__":
    unittest.main(verbosity=2)
