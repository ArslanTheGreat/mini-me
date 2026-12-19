"""Parkour.step resets a non-boolean input.sprint to nil so a truthy string cannot pick the sprint base speed. New in pass 39: pass 36 guarded the grounded flag, not input.sprint. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round08Test(unittest.TestCase):

    def test_step_sanitizes_input_sprint_flag(self) -> None:
        s = code(SRC / "shared/Parkour.luau")
        fn = s[s.index("function Parkour.step"):s.index("return Parkour")]
        guard = 'if type(input.sprint) ~= "boolean" then input.sprint = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("state.height = tonumber(state.height) or 0"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local base = if input.sprint then CFG.sprint else CFG.walk"))
        def sprint_base(v):
            if not isinstance(v, bool):
                v = None
            return 26 if v else 18
        self.assertEqual(18, sprint_base("yes"))
        self.assertEqual(18, sprint_base(1))
        self.assertEqual(26, sprint_base(True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
