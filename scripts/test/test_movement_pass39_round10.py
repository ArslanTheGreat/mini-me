"""FootDust.step resets a non-boolean stored state.wasAir to false. New in pass 39: pass 28 guarded airTime and airPeak, pass 37 guarded protectUntil, not the wasAir flag. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round10Test(unittest.TestCase):

    def test_step_sanitizes_was_air_flag(self) -> None:
        s = code(SRC / "client/FootDust.luau")
        fn = s[s.index("local function step(dt: number)"):s.index("local running = false")]
        guard = 'if type(state.wasAir) ~= "boolean" then state.wasAir = false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("updateChunks(dt)"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local character = player.Character"))
        def clean(v):
            return v if isinstance(v, bool) else False
        self.assertFalse(clean("yes"))
        self.assertFalse(clean(1))
        self.assertTrue(clean(True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
