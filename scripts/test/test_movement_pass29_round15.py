"""PlayerMoves JumpRequest sanitizes a non-finite HG_GaleUntil before the Gale extra air jump check (TEST ONLY). New in pass 29: pass 25 round 20 guarded stale jump intent and pass 28 round 07 guarded press, not the Gale timestamp. (TEST ONLY)."""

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


class MovementPass29Round15Test(unittest.TestCase):
    def test_jump_request_sanitizes_gale_until(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        req = m[m.index("UserInputService.JumpRequest:Connect(function()"):m.index("player.CharacterAdded:Connect(function(character)")]
        self.assertIn('local galeUntil = tonumber(player:GetAttribute("HG_GaleUntil")) or 0; if galeUntil ~= galeUntil or math.abs(galeUntil) == math.huge then galeUntil = 0 end', req)

        def gale(seconds, now=10.0):
            if not isinstance(seconds, (int, float)) or seconds != seconds or abs(seconds) == math.inf:
                seconds = 0.0
            return now < seconds

        self.assertFalse(gale(math.inf))
        self.assertFalse(gale(float("nan")))
        self.assertFalse(gale("bad"))
        self.assertTrue(gale(12.0))
        self.assertFalse(gale(8.0))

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
