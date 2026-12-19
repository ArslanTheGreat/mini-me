"""FootIK.planted treats a non-boolean airborne flag as airborne and does not plant the foot. New in pass 34: pass 27 round 12 guarded the weight argument and pinned the return line, not the airborne flag type; nil was treated as grounded. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round09Test(unittest.TestCase):
    def test_planted_guards_non_boolean_airborne(self) -> None:
        f = code(SRC / "client/FootIK.luau")
        start = f.index("function FootIK.planted")
        end = f.index("function FootIK.plan(", start)
        fn = f[start:end]
        guard = 'if type(airborne) ~= "boolean" then airborne = true end'
        self.assertIn(guard, fn)
        self.assertIn('return weight > 0 and reason == "flat" and not airborne', fn)
        self.assertLess(fn.index(guard), fn.index('return weight > 0 and reason == "flat" and not airborne'))

        def planted(weight, reason, airborne):
            if not isinstance(weight, (int, float)) or weight != weight or abs(weight) == float("inf"):
                weight = 0.0
            if not isinstance(airborne, bool):
                airborne = True
            return weight > 0 and reason == "flat" and not airborne

        self.assertFalse(planted(0.5, "flat", None))
        self.assertFalse(planted(0.5, "flat", "yes"))
        self.assertTrue(planted(0.5, "flat", False))
        self.assertFalse(planted(0.5, "flat", True))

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
