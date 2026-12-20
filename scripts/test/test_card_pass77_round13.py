"""Pass 77 round 13: runtime proof script exists and proves picture then fallback on a scratch clone."""
from __future__ import annotations
import shutil, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_runtime_proof_script(self) -> None:
        runtime_text(self)
        result = subprocess.run([sys.executable, str(RUNTIME_PROOF), "--help"], cwd=ROOT,
                                text=True, capture_output=True, timeout=120)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("--scratch", result.stdout + result.stderr)
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "clone"
            for rel in ("projects/hidden-gems-beta/src/shared/CardArt.luau",
                        "projects/hidden-gems-beta/src/shared/CardArtIds.luau",
                        "projects/hidden-gems-beta/src/shared/Roster.luau",
                        "projects/hidden-gems/Shared/CardArt.luau",
                        "projects/hidden-gems/Shared/CardArtIds.luau",
                        "projects/hidden-gems/Shared/Roster.luau"):
                dest = root / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / rel, dest)
            for dest in (root / "projects/hidden-gems-beta/assets/card-art", root / "projects/hidden-gems/assets/card-art"):
                dest.mkdir(parents=True, exist_ok=True)
                write_art(dest, "mica")
            run = subprocess.run([sys.executable, str(RUNTIME_PROOF), "--scratch", str(root)], cwd=ROOT,
                                 text=True, capture_output=True, timeout=120)
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            self.assertIn("hasPicture=true", run.stdout)
            self.assertIn("artMode=picture", run.stdout)
            self.assertIn("LoadState=ready", run.stdout)
            self.assertIn("hasPicture=false", run.stdout)
            self.assertIn("artMode=drawn", run.stdout)
            self.assertIn("LoadState=fallback", run.stdout)
            self.assertFalse((root / "projects/hidden-gems-beta/assets/card-art/mica.jpg").exists())
            self.assertFalse((root / "projects/hidden-gems/assets/card-art/mica.jpg").exists())

if __name__ == "__main__":
    unittest.main(verbosity=2)
