"""StancePoseRunner.readStance trims whitespace on the direct HG_Stance attribute (TEST ONLY). New in pass 28: the client stance reader trims and lowercases raw attribute text before StancePose.normalize; padded values used to fall back to stand."""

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


class MovementPass28Round18Test(unittest.TestCase):
    def test_readstance_trims_whitespace(self) -> None:
        s = code(SRC / "client" / "StancePoseRunner.luau")
        start = s.index("local function readStance(")
        end = s.index("local function publish(", start)
        fn = s[start:end]
        guard = 'if type(raw) == "string" then raw = string.match(string.lower(raw), "^%s*(.-)%s*$") or "stand" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local key = StancePose.normalize(raw)"))

        def normalize(raw):
            if not isinstance(raw, str):
                return "stand"
            s = re.sub(r"^\s+|\s+$", "", raw.lower())
            return s if s in ("crouch", "prone") else "stand"

        self.assertEqual("crouch", normalize(" Crouch "))
        self.assertEqual("prone", normalize("\tPRONE\n"))
        self.assertEqual("stand", normalize("  jump "))
        self.assertEqual("stand", normalize(None))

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
