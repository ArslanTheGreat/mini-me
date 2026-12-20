"""Pass 77 round 15: map project has its own root and assets/card-art path, and install plans both folders."""
from __future__ import annotations
import json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_map_has_own_copy(self) -> None:
        for rel in ("projects/hidden-gems/default.project.json", "projects/hidden-gems-beta/default.project.json"):
            self.assertTrue((ROOT / rel).is_file(), rel)
        self.assertNotEqual(MAP_ROOT.resolve(), BETA_ROOT.resolve())
        self.assertIn('Roster.ART_DIR = "assets/card-art"', read(ROSTER))
        self.assertIn('Roster.ART_DIR = "assets/card-art"', read(MAP_ROSTER))
        self.assertIn('"assets/card-art/" .. id .. ".jpg"', read(CARDART))
        self.assertIn('"assets/card-art/" .. id .. ".jpg"', read(MAP_ART))
        self.assertFalse((MAP_DEST / "mica.jpg").exists(), "no real art file may land in the repo in this pass")
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            src = tmp / "source"
            src.mkdir()
            full_folder(src)
            beta, mapd = stage_dests(tmp)
            result = run_install([str(src), "--beta-dest", str(beta), "--map-dest", str(mapd)])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn(f"{beta / 'mica.jpg'}", result.stdout)
            self.assertIn(f"{mapd / 'mica.jpg'}", result.stdout)
        self.assertIn("projects/hidden-gems/assets/card-art/", report_text(self))

if __name__ == "__main__":
    unittest.main(verbosity=2)
