"""MovePoseRunner.trackFor destroys a zero-length clip when no fallback exists (TEST ONLY). New in pass 28: the final length guard now destroys an unplayable built track before returning nil; pass 27 round 07 validated the state key and fallback path, not this leak."""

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


class MovementPass28Round15Test(unittest.TestCase):
    def test_track_for_destroys_zero_length_without_fallback(self) -> None:
        r = code(SRC / "client" / "MovePoseRunner.luau")
        start = r.index("function MovePoseRunner.trackFor")
        end = r.index("function MovePoseRunner.kill", start)
        fn = r[start:end]
        self.assertIn("if built then built:Destroy() end; return nil", fn)
        self.assertLess(fn.index("if ok and built and built.Length <= 0 then"), fn.index("if built then built:Destroy() end; return nil"))
        self.assertLess(fn.index("if built then built:Destroy() end; return nil"), fn.index("built.Priority"))

        def result(ok, built, length, fallback):
            destroyed = False
            if not ok or not built or length <= 0:
                if built:
                    destroyed = True
                return None, destroyed
            return built, destroyed

        self.assertEqual((None, True), result(True, "track", 0.0, None))
        self.assertEqual((None, False), result(False, None, 0.0, None))
        self.assertEqual(("track", False), result(True, "track", 1.0, None))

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
