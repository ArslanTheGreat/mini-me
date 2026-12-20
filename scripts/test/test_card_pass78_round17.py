"""Pass 78 round 17: lane status line prints both art files present and ids present."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_status_both_numbers(self) -> None:
        mod = load_status_module()
        self.assertTrue(hasattr(mod, "art_files_line"))
        result = run_status()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        lines = [l for l in result.stdout.splitlines() if l.startswith("ART FILES")]
        self.assertEqual(len(lines), 1, result.stdout)
        self.assertIn("ART FILES 0/43, IDS 22/43", lines[0])
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            beta, mapd = tmp / "beta", tmp / "map"
            beta.mkdir(); mapd.mkdir()
            for folder in (beta, mapd):
                for girl in roster_ids():
                    (folder / f"{girl}.jpg").write_bytes(b"x")
            line = mod.art_files_line(beta_dest=beta, map_dest=mapd)
            self.assertIn("ART FILES 43/43, IDS 22/43", line)
            # all 43 ids in a temp ids copy -> IDS 43/43
            ids = parse_ids(BETA_IDS)
            full = dict(ids)
            for i, girl in enumerate(missing_girls()):
                full[girl] = str(930000000000000 + i)
            ids_file = tmp / "CardArtIds.luau"
            text = read(BETA_IDS)
            extra = "".join(f'\t{g} = "{full[g]}",\n' for g in missing_girls())
            ids_file.write_text(text.replace("}\n", extra + "}\n"), encoding="utf-8")
            line2 = mod.art_files_line(beta_dest=beta, map_dest=mapd, ids_path=ids_file)
            self.assertIn("ART FILES 43/43, IDS 43/43", line2)

if __name__ == "__main__":
    unittest.main(verbosity=2)
