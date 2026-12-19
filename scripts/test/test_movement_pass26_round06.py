"""Movement audit pass 26 round 06: FootIK heartbeat rejects non-number, NaN and infinite Health (TEST ONLY).

New in pass 26: the foot planting heartbeat now checks Health is a finite number before the
dead compare, so a string, NaN or infinite Health stops planting and a NaN body cannot keep
stale foot targets alive. Pass 25 round 11 guarded start only; the live heartbeat was open.
"""

from __future__ import annotations

import math
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass26Round06Test(unittest.TestCase):
    def test_heartbeat_rejects_bad_health_types(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        start = f.index("state.connection = game:GetService")
        end = f.index("return state", start)
        fn = f[start:end]
        self.assertIn('type(state.humanoid.Health) ~= "number"', fn)
        self.assertIn("state.humanoid.Health ~= state.humanoid.Health", fn)
        self.assertIn("math.abs(state.humanoid.Health) == math.huge", fn)
        self.assertIn("state.humanoid.Health <= 0", fn)
        self.assertLess(fn.index('type(state.humanoid.Health) ~= "number"'), fn.index("state.humanoid.Health <= 0"))
        self.assertLess(fn.index("state.humanoid.Health <= 0"), fn.index("FootIK.stop(character)"))

        def alive(health):
            return isinstance(health, (int, float)) and health == health and abs(health) != math.inf and health > 0

        self.assertFalse(alive("100"))
        self.assertFalse(alive(float("nan")))
        self.assertFalse(alive(math.inf))
        self.assertFalse(alive(0))
        self.assertTrue(alive(100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "FootIK.luau").read_bytes(),
            (MAP / "Client" / "FootIK.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
