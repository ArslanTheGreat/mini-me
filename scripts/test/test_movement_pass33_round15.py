"""GaleWind.play reads payload.seconds only from a number or string and falls back to Gale.SECONDS for a table or boolean. New in pass 33: pass 27 guarded infinite Health, not a table payload.seconds passed to tonumber. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass33Round15Test(unittest.TestCase):
    def test_play_guards_seconds_type(self) -> None:
        g = code(SRC / "client/GaleWind.luau")
        start = g.index("function Gale.play")
        end = g.index("return Gale", start)
        fn = g[start:end]
        needle = "local rawSeconds = payload.seconds; local seconds = if type(rawSeconds) == \"number\" or type(rawSeconds) == \"string\" then tonumber(rawSeconds) or Gale.SECONDS else Gale.SECONDS"
        self.assertIn(needle, fn)
        self.assertNotIn("local seconds = tonumber(payload.seconds) or Gale.SECONDS", fn)

        def seconds(raw):
            if not isinstance(raw, bool) and isinstance(raw, (int, float, str)):
                try:
                    v = float(raw)
                except ValueError:
                    return 6.0
                return v
            return 6.0

        self.assertEqual(6.0, seconds({}))
        self.assertEqual(6.0, seconds(True))
        self.assertEqual(6.0, seconds("bad"))
        self.assertEqual(3.0, seconds(3.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/GaleWind.luau").read_bytes(), (MAP / "Client/GaleWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
