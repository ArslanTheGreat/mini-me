"""FootDust.footAt ignores a non-string side before building the leg name. New in pass 44: pass 36 guarded the character Instance, not side."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round10Test(unittest.TestCase):

    def test_foot_at_ignores_non_string_side(self) -> None:
        s = code(SRC / "client/FootDust.luau")
        fn = s[s.index("local function footAt(character, root, side)"):s.index("local function stopStepSounds")]
        guard = 'if type(side) ~= "string" then side = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('if typeof(character) ~= "Instance" then return Vector3.zero, "root" end'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("if side then"))
        def side_name(side):
            if not isinstance(side, str):
                side = None
            return (side + " Leg") if side else "none"
        self.assertEqual("none", side_name(5))
        self.assertEqual("none", side_name(None))
        self.assertEqual("Left Leg", side_name("Left"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
