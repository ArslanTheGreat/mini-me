"""FootIK.start refuses a non-Instance character before character:FindFirstChildOfClass. New in pass 36: pass 25 round 11 and pass 27 round 11 guarded Health, pass 29 round 16 guarded the root BasePart, not a number or string character that errored at the rig lookup. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round11Test(unittest.TestCase):
    def test_start_requires_instance_character(self) -> None:
        f = code(SRC / "client/FootIK.luau")
        start = f.index("function FootIK.start(character)")
        end = f.index("function FootIK.stop", start)
        fn = f[start:end]
        guard = 'if typeof(character) ~= "Instance" then return nil, "no character" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('character:FindFirstChildOfClass("Humanoid")'))
        self.assertLess(fn.index(guard), fn.index("if humanoid.RigType"))

        def start(character):
            if character is None or character != "Instance":
                return (None, "no character")
            return ("ok", None)

        self.assertEqual((None, "no character"), start(5))
        self.assertEqual((None, "no character"), start("Folder"))
        self.assertEqual((None, "no character"), start(None))
        self.assertEqual(("ok", None), start("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootIK.luau").read_bytes(), (MAP / "Client/FootIK.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
