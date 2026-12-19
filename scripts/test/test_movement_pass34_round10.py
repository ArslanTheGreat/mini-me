"""FootIK.step passes an empty filter table to RaycastParams when state.filter is not a table. New in pass 34: pass 30 guarded the state table and pass 32 guarded target and weight, not a corrupted FilterDescendantsInstances value; a string filter errored on the raycast params assignment. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round10Test(unittest.TestCase):
    def test_step_guards_filter_table(self) -> None:
        s = code(SRC / "client/FootIK.luau")
        start = s.index("function FootIK.step")
        end = s.index("function FootIK.start", start)
        fn = s[start:end]
        guard = 'params.FilterDescendantsInstances = if type(state.filter) == "table" then state.filter else {} end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("local params = RaycastParams.new()"), fn.index(guard))

        def filter_for(raw):
            return raw if isinstance(raw, list) else []

        self.assertEqual([], filter_for("bad"))
        self.assertEqual([], filter_for(5))
        self.assertEqual(["part"], filter_for(["part"]))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootIK.luau").read_bytes(),
            (MAP / "Client/FootIK.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
