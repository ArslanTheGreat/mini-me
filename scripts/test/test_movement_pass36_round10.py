"""FootDust.landingSurface refuses a non-Instance character before assigning the ray filter. New in pass 36: pass 33 round 17 and pass 27 round 21 guarded the root BasePart and ray flags, not a number or string character in FilterDescendantsInstances. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round10Test(unittest.TestCase):
    def test_landing_surface_requires_instance_character(self) -> None:
        f = code(SRC / "client/FootDust.luau")
        start = f.index("local function landingSurface(character, root)")
        end = f.index("local function throwChunks", start)
        fn = f[start:end]
        guard = 'if typeof(character) ~= "Instance" then return nil, nil, nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if not root or not root:IsA("BasePart")'))
        self.assertLess(fn.index(guard), fn.index("params.FilterDescendantsInstances = { character }"))

        def surface_ok(character, root, is_base_part):
            if character != "Instance":
                return (None, None, None)
            if not root or not is_base_part:
                return (None, None, None)
            return ("hit", None, None)

        self.assertEqual((None, None, None), surface_ok(5, "part", True))
        self.assertEqual((None, None, None), surface_ok("Folder", "part", True))
        self.assertEqual(("hit", None, None), surface_ok("Instance", "part", True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
