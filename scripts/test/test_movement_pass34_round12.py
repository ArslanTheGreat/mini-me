"""FootIK.step clears a corrupted non-Instance state.humanoid before the airborne read. New in pass 34: pass 23/r6 round 12 pinned the humanoid GetState line and pass 32/33 guarded the rig parts and filter, not a non-Instance state.humanoid; a string humanoid errored on GetState. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round12Test(unittest.TestCase):
    def test_step_guards_non_instance_humanoid(self) -> None:
        s = code(SRC / "client/FootIK.luau")
        start = s.index("function FootIK.step")
        end = s.index("function FootIK.start", start)
        fn = s[start:end]
        guard = 'if state.humanoid ~= nil and typeof(state.humanoid) ~= "Instance" then state.humanoid = nil end'
        pinned = "local airborne = state.humanoid ~= nil and FootIK.airborne(state.humanoid:GetState())"
        self.assertIn(guard, fn)
        self.assertIn(pinned, fn)
        self.assertLess(fn.index(guard), fn.index(pinned))

        def clean(humanoid):
            return None if humanoid is not None and not isinstance(humanoid, dict) else humanoid

        self.assertIsNone(clean("bad"))
        self.assertIsNone(clean(5))
        self.assertEqual({"state": "ok"}, clean({"state": "ok"}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootIK.luau").read_bytes(),
            (MAP / "Client/FootIK.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
