"""FootDust.footAt refuses a non-Instance root before the fallback root:IsA. New in pass 45: pass 36 guarded the character Instance and pass 24 guarded finite root positions, not the root type itself. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass45Round01Test(unittest.TestCase):

    def test_foot_at_guards_non_instance_root(self) -> None:
        s = code(SRC / "client/FootDust.luau")
        fn = s[s.index("local function footAt(character, root, side)"):s.index("local function stopStepSounds")]
        guard = 'if typeof(root) ~= "Instance" then root = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('if typeof(character) ~= "Instance" then return Vector3.zero, "root" end'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index('if root and root:IsA("BasePart")'))

        def root_ok(root):
            if not isinstance(root, str):
                root = None
            return root

        self.assertIsNone(root_ok(5))
        self.assertIsNone(root_ok(None))
        self.assertEqual("part", root_ok("part"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
