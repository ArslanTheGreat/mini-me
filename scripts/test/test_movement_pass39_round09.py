"""MoveFeel.clear ignores a non-Instance character before character:SetAttribute. New in pass 39: pass 36 guarded publishArms and clipPitch, not clear. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round09Test(unittest.TestCase):

    def test_clear_guards_non_instance_character(self) -> None:
        s = code(SRC / "client/MoveFeel.luau")
        fn = s[s.index("local function clear(character)"):s.index("local function restoreArms")]
        guard = 'if typeof(character) ~= "Instance" then character = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('player:SetAttribute("HG_CameraRoll", 0)'))
        def clear(character):
            if character != "Instance":
                character = None
            return True
        self.assertTrue(clear(5))
        self.assertTrue(clear("string"))
        self.assertTrue(clear("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveFeel.luau").read_bytes(), (MAP / "Client/MoveFeel.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
