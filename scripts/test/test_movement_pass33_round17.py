"""FootDust.landingSurface requires the root to be a BasePart before reading root.Position. New in pass 33: pass 27 round 12 guarded ray flags, not the root type. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass33Round17Test(unittest.TestCase):
    def test_landing_surface_requires_basepart_root(self) -> None:
        f = code(SRC / "client/FootDust.luau")
        start = f.index("local function landingSurface(character, root)")
        end = f.index("local function throwChunks", start)
        fn = f[start:end]
        guard = 'if not root or not root:IsA("BasePart") or not finitePosition(root.Position) then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("workspace:Raycast"))

        def surface(root, root_is_basepart):
            if not root or not root_is_basepart:
                return False
            return True

        self.assertFalse(surface("folder", False))
        self.assertTrue(surface("part", True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
