"""Movement audit pass 27 round 13: StancePoseRunner.publish sanitizes non-finite HipHeight (TEST ONLY).

New in pass 27: StancePoseRunner.publish now falls back from a non-number, NaN or infinite current HipHeight to the finite baseHipHeight or 0 before the signature and attribute write.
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


class MovementPass27Round13Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        s = code(SRC / "client" / "StancePoseRunner.luau")
        start = s.index("local function publish(entry, key)")
        end = s.index("local function frame", start)
        fn = s[start:end]
        guard1 = 'if type(currentHip) ~= "number" or currentHip ~= currentHip or math.abs(currentHip) == math.huge then currentHip = entry.baseHipHeight end'
        guard2 = 'if type(currentHip) ~= "number" or currentHip ~= currentHip or math.abs(currentHip) == math.huge then currentHip = 0 end'
        self.assertIn(guard1, fn)
        self.assertIn(guard2, fn)
        signature = 'local signature = string.format("%s|%.3f", key, currentHip)'
        self.assertLess(fn.index(guard1), fn.index(signature))
        self.assertLess(fn.index(guard2), fn.index(signature))
        self.assertLess(fn.index(guard1), fn.index(guard2))

        def signature_of(key, hip, base):
            current = hip if isinstance(hip, (int, float)) else base
            if not isinstance(current, (int, float)) or current != current or abs(current) == math.inf:
                current = base
            if not isinstance(current, (int, float)) or current != current or abs(current) == math.inf:
                current = 0.0
            return f"{key}|{current:.3f}"

        self.assertEqual("crouch|5.000", signature_of("crouch", float("nan"), 5.0))
        self.assertEqual("crouch|5.000", signature_of("crouch", math.inf, 5.0))
        self.assertEqual("crouch|0.000", signature_of("crouch", float("nan"), float("nan")))
        self.assertEqual("crouch|3.560", signature_of("crouch", 3.56, 5.0))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/StancePoseRunner.luau").read_bytes(),
            (MAP / "Client/StancePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
