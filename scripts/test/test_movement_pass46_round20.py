"""SprintWind.setGaleRate resets a non-boolean on flag to false before emitter Rate writes. New in pass 46: pass 44 guarded setGaleRate count and lifetime; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round20Test(unittest.TestCase):

    def test_set_gale_rate_requires_boolean_on(self) -> None:
        s = code(SRC / "client/SprintWind.luau")
        fn = s[s.index("local function setGaleRate"):s.index("local function clearHost")]
        guard = 'if type(on) ~= "boolean" then on = false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("for _, emitter in ipairs(emitters) do"))
        self.assertLess(fn.index(guard), fn.index("if on then"))
        def rate(on):
            return on if isinstance(on, bool) else False
        self.assertFalse(rate("true"))
        self.assertFalse(rate(1))
        self.assertTrue(rate(True))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/SprintWind.luau").read_bytes(), (MAP / "Client/SprintWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
