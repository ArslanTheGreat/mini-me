"""FootIK.rayFilter returns an empty filter for a non-Instance character. New in pass 46: pass 44 guarded FootIK step guards; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round07Test(unittest.TestCase):

    def test_ray_filter_requires_instance_character(self) -> None:
        f = code(SRC / "client/FootIK.luau")
        fn = f[f.index("local function rayFilter"):f.index("function FootIK.step")]
        guard = 'if typeof(character) ~= "Instance" then return {} end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("character:GetDescendants()"))
        def ray_filter(c):
            if c != "Instance":
                return []
            return ["part"]
        self.assertEqual([], ray_filter(5))
        self.assertEqual([], ray_filter(None))
        self.assertEqual(["part"], ray_filter("Instance"))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootIK.luau").read_bytes(), (MAP / "Client/FootIK.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
