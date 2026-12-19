"""StancePoseRunner.frame restores stand and publishes stand when Humanoid Health is infinite (TEST ONLY). New in pass 29: pass 28 round 17 recaptured replaced rig parts and pass 27 round 13 guarded publish HipHeight, not infinite Health. (TEST ONLY)."""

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


class MovementPass29Round17Test(unittest.TestCase):
    def test_frame_treats_infinite_health_as_dead(self) -> None:
        s = code(SRC / "client" / "StancePoseRunner.luau")
        start = s.index("local function frame(_dt)")
        end = s.index("player.CharacterRemoving:Connect", start)
        fn = s[start:end]
        bad = 'if not humanoid or not humanoid.Parent or (type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health or math.abs(humanoid.Health) == math.huge or humanoid.Health <= 0) or humanoid.Sit == true or humanoid.PlatformStand == true then'
        self.assertIn(bad, fn)
        self.assertIn('publish(state, "stand")', fn)

        def dead(health):
            if not isinstance(health, (int, float)) or health != health:
                return True
            if abs(health) == math.inf:
                return True
            return health <= 0

        self.assertTrue(dead(math.inf))
        self.assertTrue(dead(-math.inf))
        self.assertTrue(dead(float("nan")))
        self.assertTrue(dead(0))
        self.assertFalse(dead(100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/StancePoseRunner.luau").read_bytes(),
            (MAP / "Client/StancePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
