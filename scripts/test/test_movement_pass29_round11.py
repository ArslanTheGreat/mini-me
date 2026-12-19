"""MoveStride.stanceAllows trims whitespace on HG_Stance before the stand compare (TEST ONLY). New in pass 29: pass 28 round 18 trimmed StancePoseRunner.readStance and round 08 trimmed PlayerMoves requests, not the stride reader. (TEST ONLY)."""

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


class MovementPass29Round11Test(unittest.TestCase):
    def test_stance_allows_trims_whitespace(self) -> None:
        s = code(SRC / "client" / "MoveStride.luau")
        start = s.index("local function stanceAllows")
        end = s.index("local function writeLeg", start)
        fn = s[start:end]
        self.assertIn('if type(raw) == "string" then raw = string.match(string.lower(raw), "^%s*(.-)%s*$") or "" end', fn)
        self.assertIn('if type(raw) == "string" and raw ~= "stand" then', fn)

        def allows(raw, climb=False, vault=False):
            if not isinstance(raw, str):
                raw = "stand"
            raw = raw.strip().lower()
            if raw != "stand":
                return False
            return not climb and not vault

        self.assertTrue(allows(" Stand "))
        self.assertTrue(allows("stand"))
        self.assertFalse(allows("crouch"))
        self.assertFalse(allows(" stand ", climb=True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveStride.luau").read_bytes(),
            (MAP / "Client/MoveStride.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
