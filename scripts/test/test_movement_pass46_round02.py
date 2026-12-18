"""Parkour.step resets a non-boolean input.dive to false so a truthy string cannot turn a slide into a roll. New in pass 46: pass 44 guarded jump and dash; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round02Test(unittest.TestCase):

    def test_dive_flag_is_boolean(self) -> None:
        s = code(SRC / "shared/Parkour.luau")
        fn = s[s.index("function Parkour.step"):]
        guard = 'if type(input.dive) ~= "boolean" then input.dive = false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("elseif input.dive and CFG.roll.on"))
        def norm(v):
            return v if isinstance(v, bool) else False
        self.assertFalse(norm("go"))
        self.assertTrue(norm(True))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
