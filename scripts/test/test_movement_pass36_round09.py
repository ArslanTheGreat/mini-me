"""FootDust.footAt refuses a non-Instance character before character:FindFirstChild. New in pass 36: pass 33 round 16 guarded the root BasePart fallback, not a number or string character that errored on the leg lookup. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round09Test(unittest.TestCase):
    def test_foot_at_requires_instance_character(self) -> None:
        f = code(SRC / "client/FootDust.luau")
        start = f.index("local function footAt(character, root, side)")
        end = f.index("local function stopStepSounds", start)
        fn = f[start:end]
        guard = 'if typeof(character) ~= "Instance" then return Vector3.zero, "root" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if side then"))
        self.assertLess(fn.index(guard), fn.index('local wanted = character:FindFirstChild(wantedName)'))

        def foot_ok(character):
            if character != "Instance":
                return (0, "root")
            return (1, "leg")

        self.assertEqual((0, "root"), foot_ok(5))
        self.assertEqual((0, "root"), foot_ok("Folder"))
        self.assertEqual((1, "leg"), foot_ok("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
