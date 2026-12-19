"""MovePoseRunner.attach refuses a non-number, NaN, infinite or non-positive Humanoid Health. New in pass 30: pass 16 refused only a number Health at or below 0 and pass 29 round 17 guarded StancePoseRunner infinite Health, not attach. (TEST ONLY)."""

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


class MovementPass30Round11Test(unittest.TestCase):
    def test_attach_rejects_non_number_and_infinite_health(self) -> None:
        p = code(SRC / "client/MovePoseRunner.luau")
        start = p.index("function MovePoseRunner.attach")
        end = p.index("function MovePoseRunner.detach", start)
        fn = p[start:end]
        needles = (
            'if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health or math.abs(humanoid.Health) == math.huge or not (humanoid.Health > 0) then return refuse(character, "dead Humanoid") end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def refuse(health):
            ok = isinstance(health, (int, float)) and health == health and abs(health) != math.inf and health > 0
            return None if ok else "dead Humanoid"

        self.assertEqual("dead Humanoid", refuse("100"))
        self.assertEqual("dead Humanoid", refuse(math.inf))
        self.assertEqual("dead Humanoid", refuse(float("nan")))
        self.assertEqual("dead Humanoid", refuse(0))
        self.assertIsNone(refuse(100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MovePoseRunner.luau").read_bytes(),
            (MAP / "Client/MovePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
