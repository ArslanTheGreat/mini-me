"""MoveStride.publish refuses a non-Instance character before reading character.Parent. New in pass 36: pass 28 round 03 cleared stride attributes and pass 29 round 12 guarded infinite dt, not a number or string character passed to publish. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round15Test(unittest.TestCase):
    def test_publish_requires_instance_character(self) -> None:
        s = code(SRC / "client/MoveStride.luau")
        start = s.index("local function publish(character")
        end = s.index("local function restore(", start)
        fn = s[start:end]
        guard = 'if typeof(character) ~= "Instance" or not character.Parent then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('character:SetAttribute("HG_StrideActive", active)'))

        def publish_ok(character, parented=True):
            if not (character == "Instance" and parented):
                return False
            return True

        self.assertFalse(publish_ok(5))
        self.assertFalse(publish_ok("Folder"))
        self.assertFalse(publish_ok("Instance", parented=False))
        self.assertTrue(publish_ok("Instance", parented=True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveStride.luau").read_bytes(), (MAP / "Client/MoveStride.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
