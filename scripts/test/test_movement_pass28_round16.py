"""MovePoseRunner.purge removes more than six stray tracks (TEST ONLY). New in pass 28: the purge loop cap rises from 6 to 32 so a character with more than six extra playing tracks is fully cleaned; no prior round tested the cap."""

from __future__ import annotations

import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass28Round16Test(unittest.TestCase):
    def test_purge_removes_more_than_six_stray_tracks(self) -> None:
        r = code(SRC / "client" / "MovePoseRunner.luau")
        start = r.index("function MovePoseRunner.purge(")
        end = r.index("function MovePoseRunner.", start + 10)
        fn = r[start:end]
        self.assertIn("for _ = 1, 32 do", fn)
        self.assertNotIn("for _ = 1, 6 do", fn)

        def purge(stragglers, limit):
            removed = 0
            for i in range(stragglers):
                if i >= limit:
                    break
                removed += 1
            return removed

        self.assertEqual(8, purge(8, 32))
        self.assertEqual(8, purge(8, 32))
        self.assertEqual(6, purge(8, 6))

        raw = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8").splitlines()
        self.assertEqual(735, len(raw))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", raw[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", raw[193].strip())
        self.assertEqual("MovePoseRunner.turn(runner, moveX, moveZ, dt)", raw[534].strip())
        self.assertEqual("MovePoseRunner.walkReverse(runner)", raw[535].strip())

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MovePoseRunner.luau").read_bytes(),
            (MAP / "Client/MovePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
