"""StancePose.normalize trims whitespace before lowercasing the stance name. New in pass 32: pass 28 round 18 trimmed only StancePoseRunner.readStance's direct attribute read, not the shared normalize helper; a padded name from a direct caller fell back to stand. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round09Test(unittest.TestCase):
    def test_normalize_trims_whitespace(self) -> None:
        s = code(SRC / "shared/StancePose.luau")
        start = s.index("function StancePose.normalize")
        end = s.index("function StancePose.get", start)
        fn = s[start:end]
        needle = 'local key = string.match(string.lower(name), "^%s*(.-)%s*$") or "stand"'
        self.assertIn(needle, fn)

        def normalize(name):
            if not isinstance(name, str):
                return "stand"
            key = name.strip().lower()
            return key if key in ("crouch", "prone") else "stand"

        self.assertEqual("crouch", normalize("  Crouch "))
        self.assertEqual("prone", normalize("\tPRONE\n"))
        self.assertEqual("stand", normalize(" jump "))
        self.assertEqual("stand", normalize(None))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/StancePose.luau").read_bytes(),
            (MAP / "Shared/StancePose.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
