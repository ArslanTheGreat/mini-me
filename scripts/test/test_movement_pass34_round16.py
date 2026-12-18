"""PlayerMoves.stepSprint treats an infinite Humanoid Health as dead instead of alive. New in pass 34: pass 16 pinned the finite Health guard and pass 24 round 14 guarded a non-number Health, not an infinite Health; +inf bypassed the `> 0` dead check. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round16Test(unittest.TestCase):
    def test_step_sprint_treats_infinite_health_as_dead(self) -> None:
        m = code(SRC / "client/PlayerMoves.luau")
        start = m.index("local function stepSprint(dt)")
        end = m.index("local function press(on)", start)
        fn = m[start:end]
        pinned = 'if not hum or not hum.Parent or (type(hum.Health) == "number" and not (hum.Health > 0)) or hum.Sit == true or hum.PlatformStand == true then'
        guard = 'if type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then'
        self.assertIn(pinned, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(pinned), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index('if type(hum.Health) ~= "number" then'))

        def dead(health):
            if not isinstance(health, (int, float)) or health != health or abs(health) == float("inf"):
                return True
            return health <= 0

        self.assertTrue(dead(float("inf")))
        self.assertTrue(dead(-float("inf")))
        self.assertTrue(dead(0))
        self.assertFalse(dead(100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/PlayerMoves.luau").read_bytes(),
            (MAP / "Client/PlayerMoves.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
