"""Parkour.step resets a non-boolean input.dash to false so a truthy string cannot start a dash. New in pass 44: pass 39 guarded input.sprint only."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round06Test(unittest.TestCase):

    def test_step_resets_non_boolean_dash(self) -> None:
        s = code(SRC / "shared/Parkour.luau")
        fn = s[s.index("function Parkour.step"):]
        guard = 'if type(input.dash) ~= "boolean" then input.dash = false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('if type(input.sprint) ~= "boolean" then input.sprint = nil end'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("and input.dash\n"))
        def dash_flag(v):
            return v if isinstance(v, bool) else False
        self.assertFalse(dash_flag("yes"))
        self.assertFalse(dash_flag(1))
        self.assertTrue(dash_flag(True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
