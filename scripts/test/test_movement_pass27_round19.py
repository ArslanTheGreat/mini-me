"""Movement audit pass 27 round 19: Parkour.step trims whitespace around the stance name (TEST ONLY).

New in pass 27: Parkour.step now trims leading and trailing whitespace from input.stance before lowercasing/matching stand, crouch or prone.
"""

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


class MovementPass27Round19Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        block = p[p.index('if type(input.stance) == "string" then'):p.index("elseif input.prone == true then")]
        self.assertIn('local s = string.lower(input.stance)', block)
        self.assertIn('s = string.match(s, "^%s*(.-)%s*$") or ""', block)
        self.assertLess(block.index("local s = string.lower(input.stance)"), block.index('s = string.match(s,'))
        self.assertLess(block.index('s = string.match(s,'), block.index('if s == "stand" or s == "crouch" or s == "prone" then'))

        def requested(raw):
            if isinstance(raw, str):
                s = raw.lower().strip()
                if s in ("stand", "crouch", "prone"):
                    return s
            return None

        self.assertEqual("crouch", requested("  Crouch  "))
        self.assertEqual("prone", requested("\tprone\n"))
        self.assertEqual("stand", requested(" stand "))
        self.assertIsNone(requested("   "))
        self.assertIsNone(requested("slide"))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/Parkour.luau").read_bytes(),
            (MAP / "Shared/Parkour.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
