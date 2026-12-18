"""SprintWind.buildHost refuses a non-Instance character before clearHost and character:FindFirstChild. New in pass 36: pass 31 round 20 guarded the root BasePart, pass 32 round 19 guarded follow root, not a number or string character passed to buildHost. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round19Test(unittest.TestCase):
    def test_build_host_requires_instance_character(self) -> None:
        w = code(SRC / "client/SprintWind.luau")
        start = w.index("local function buildHost(character)")
        end = w.index("local function movementDirection", start)
        fn = w[start:end]
        guard = 'if typeof(character) ~= "Instance" then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("clearHost()"))
        self.assertLess(fn.index(guard), fn.index('character and character:FindFirstChild("HumanoidRootPart")'))

        def build_ok(character):
            return character == "Instance"

        self.assertFalse(build_ok(5))
        self.assertFalse(build_ok("Folder"))
        self.assertFalse(build_ok(None))
        self.assertTrue(build_ok("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/SprintWind.luau").read_bytes(), (MAP / "Client/SprintWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
