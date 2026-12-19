"""PlayerMoves.paramsFor refuses a non-Instance character before RaycastParams filter writes. New in pass 46: pass 44 guarded stamp/call cases, not the cached ray filter character. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round14Test(unittest.TestCase):
    def test_params_for_normalizes_non_instance_character(self) -> None:
        s = code(SRC / "client/PlayerMoves.luau")
        fn = s[s.index("local function paramsFor"):s.index("local function flatUnit")]
        guard = 'if typeof(character) ~= "Instance" then character = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if probeParams and probeParamsChar == character"))
        self.assertLess(fn.index(guard), fn.index("params.FilterDescendantsInstances"))
        self.assertIn("params.FilterDescendantsInstances = if character then { character } else {}", fn)
        def params_char(c):
            if c != "Instance":
                c = None
            return c
        self.assertIsNone(params_char(5))
        self.assertIsNone(params_char(None))
        self.assertEqual("Instance", params_char("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
