"""Landing.effect normalizes a non-string tier to none before indexing effects. New in pass 46: pass 44 guarded classify speed; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round05Test(unittest.TestCase):

    def test_effect_requires_string_tier(self) -> None:
        s = code(SRC / "shared/Landing.luau")
        fn = s[s.index("function Landing.effect"):s.index("function Landing.damage")]
        guard = 'if type(tier) ~= "string" then tier = "none" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if tier == "none"'))
        def effect(tier):
            if not isinstance(tier, str):
                tier = "none"
            if tier == "none":
                return (0, 0, 0, 0)
            return (1, 1, 1, 1)
        self.assertEqual((0, 0, 0, 0), effect(5))
        self.assertEqual((0, 0, 0, 0), effect(None))
        self.assertEqual((1, 1, 1, 1), effect("heavy"))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Landing.luau").read_bytes(), (MAP / "Shared/Landing.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
