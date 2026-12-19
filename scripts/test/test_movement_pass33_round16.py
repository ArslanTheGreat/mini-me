"""FootDust.footAt requires the root to be a BasePart before reading root.Position as the fallback foot. New in pass 33: pass 14 guarded finite positions, not a Folder root. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass33Round16Test(unittest.TestCase):
    def test_foot_at_requires_basepart_root(self) -> None:
        f = code(SRC / "client/FootDust.luau")
        start = f.index("local function footAt(character, root, side)")
        end = f.index("local function stopStepSounds", start)
        fn = f[start:end]
        self.assertIn('if root and root:IsA("BasePart") and finitePosition(root.Position) then', fn)
        self.assertNotIn("if finitePosition(root.Position) then", fn)

        def fallback(root, root_is_basepart, finite=True):
            if root and root_is_basepart and finite:
                return ("root", True)
            return (0, False)

        self.assertEqual((0, False), fallback("folder", False))
        self.assertEqual(("root", True), fallback("part", True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
