"""Parkour.step resets a non-boolean stored state.boosting to false. New in pass 39: pass 31 guarded state.energy and pass 35/37 guarded other stored fields, not state.boosting. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round06Test(unittest.TestCase):

    def test_step_sanitizes_stored_boosting(self) -> None:
        s = code(SRC / "shared/Parkour.luau")
        fn = s[s.index("function Parkour.step"):s.index("return Parkour")]
        guard = 'if type(state.boosting) ~= "boolean" then state.boosting = false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("state.energy = math.clamp(energy, 0, 1)"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("if input.boost and CFG.boost.on"))
        def clean(v):
            return v if isinstance(v, bool) else False
        self.assertFalse(clean("yes"))
        self.assertFalse(clean(1))
        self.assertTrue(clean(True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
