"""Pass 77 round 10: README and system extras in the art folder stay untouched."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_extras_survive_apply(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            src = tmp / "source"
            src.mkdir()
            full_folder(src)
            beta, mapd = stage_dests(tmp)
            beta.mkdir(parents=True)
            (beta / "README.txt").write_text("keep me\n", encoding="utf-8")
            (beta / "thumbs.db").write_bytes(b"junk")
            result = run_install([str(src), "--apply", "--beta-dest", str(beta), "--map-dest", str(mapd)])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual((beta / "README.txt").read_text(encoding="utf-8"), "keep me\n")
            self.assertEqual((beta / "thumbs.db").read_bytes(), b"junk")
            self.assertIn("README.txt", files_in(beta))
            self.assertEqual(len([n for n in files_in(beta) if n.endswith(".jpg")]), 43)
            self.assertEqual(len([n for n in files_in(mapd) if n.endswith(".jpg")]), 43)

if __name__ == "__main__":
    unittest.main(verbosity=2)
