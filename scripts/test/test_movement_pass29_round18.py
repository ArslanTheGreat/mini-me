"""GaleWind.play treats a non-table payload as an empty table instead of indexing a number (TEST ONLY). New in pass 29: pass 25 round 13 and pass 27 round 14 guarded Health, not the payload type. (TEST ONLY)."""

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


class MovementPass29Round18Test(unittest.TestCase):
    def test_play_accepts_non_table_payload(self) -> None:
        s = code(SRC / "client" / "GaleWind.luau")
        start = s.index("function Gale.play(payload: any)")
        end = s.index("return Gale", start)
        fn = s[start:end]
        # Refreshed pin: pass 57 fixes the stray end at line 44; the valid Luau if-expression has no end.
        self.assertIn('payload = if type(payload) == "table" then payload else {}', fn)
        self.assertNotIn('then payload else {} end', fn)
        self.assertNotIn("payload = payload or {}", fn)

        def play(payload):
            if not isinstance(payload, dict):
                payload = {}
            seconds = payload.get("seconds")
            seconds = float(seconds) if isinstance(seconds, (int, float)) else 6.0
            if seconds != seconds or abs(seconds) == math.inf or seconds <= 0:
                return False
            return True

        self.assertTrue(play(None))
        self.assertTrue(play(5))
        self.assertTrue(play("bad"))
        self.assertTrue(play({}))
        self.assertTrue(play({"seconds": 3}))
        self.assertFalse(play({"seconds": 0}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/GaleWind.luau").read_bytes(),
            (MAP / "Client/GaleWind.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
