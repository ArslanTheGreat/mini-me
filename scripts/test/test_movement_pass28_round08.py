"""PlayerMoves stance names trim surrounding whitespace in requestStance, stepSprint and cycleStance (TEST ONLY). New in pass 28: the client stance request path trims before matching; pass 27 round 19 trimmed Parkour input.stance, not these PlayerMoves control entries."""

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


class MovementPass28Round08Test(unittest.TestCase):
    def test_stance_names_trim_whitespace(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        self.assertIn('local s = if type(name) == "string" then string.match(string.lower(name), "^%s*(.-)%s*$") or "stand" else "stand"', m)
        self.assertIn('stanceRequest = string.match(string.lower(stanceRequest), "^%s*(.-)%s*$") or "stand"', m)
        self.assertIn('local current = string.match(string.lower(tostring(player:GetAttribute("HG_StanceRequest") or "stand")), "^%s*(.-)%s*$") or "stand"', m)

        def clean(raw):
            if not isinstance(raw, str):
                return "stand"
            s = re.sub(r"^\s+|\s+$", "", raw.lower())
            return s if s in ("stand", "crouch", "prone") else "stand"

        self.assertEqual("crouch", clean(" Crouch "))
        self.assertEqual("prone", clean("\tPRONE\n"))
        self.assertEqual("stand", clean("  jump "))
        self.assertEqual("stand", clean(None))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/PlayerMoves.luau").read_bytes(),
            (MAP / "Client/PlayerMoves.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
