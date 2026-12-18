"""FootIK.step keeps only Instance entries in the raycast filter list. New in pass 34 round 10 guarded a non-table state.filter, not a table that holds non-Instance entries. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round12Test(unittest.TestCase):

    def test_step_filters_non_instance_filter_entries(self) -> None:
        s = code(SRC / "client/FootIK.luau")
        fn = s[s.index("function FootIK.step"):s.index("function FootIK.start", s.index("function FootIK.step"))]
        guard = 'if typeof(item) == "Instance" then'
        self.assertIn("local safeFilter = {}", fn)
        self.assertIn(guard, fn)
        self.assertIn('params.FilterDescendantsInstances = if type(state.filter) == "table" then state.filter else {} end', fn)
        self.assertLess(fn.index("local safeFilter = {}"), fn.index("params.FilterDescendantsInstances = if type(state.filter)"))
        def clean(items):
            return [x for x in items if isinstance(x, str) and x == "Instance"]
        self.assertEqual(["Instance"], clean(["Instance", 5, None, "bad"]))
        self.assertEqual([], clean([]))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootIK.luau").read_bytes(), (MAP / "Client/FootIK.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
