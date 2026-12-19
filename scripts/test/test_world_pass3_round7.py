"""World pass 3 round 7: Guidance BETA restore must use finite-number guards like map."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class GuidanceRestoreFiniteTest(unittest.TestCase):
    def test_restore_uses_finite_number_for_quest_counts(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("local function finiteNumber(value, fallback)", src, path)
            self.assertIn("s.step = math.clamp(math.floor(finiteNumber(saved.step, 1)), 1, #STEPS + 1)", src, path)
            self.assertIn("s.breaks = math.max(0, math.floor(finiteNumber(saved.breaks, 0)))", src, path)
            self.assertIn("s.stepBreaks = math.max(0, math.floor(finiteNumber(saved.stepBreaks, 0)))", src, path)
            self.assertIn("s.taken = math.max(0, math.floor(finiteNumber(saved.taken, 0)))", src, path)
            self.assertIn("s.cut = math.max(0, math.floor(finiteNumber(saved.cut, 0)))", src, path)
            self.assertIn("s.dark = math.max(0, math.floor(finiteNumber(saved.dark, 0)))", src, path)
            self.assertIn("s.earned = math.max(0, math.floor(finiteNumber(saved.earned, 0)))", src, path)
            self.assertIn("s.pulls = math.max(0, math.floor(finiteNumber(saved.pulls, 0)))", src, path)
            self.assertIn("s.kills = math.max(0, math.floor(finiteNumber(saved.kills, 0)))", src, path)
            # NPC pass 14 round 15 (44d9d566) clamped a negative saved lastDust to 0.
            self.assertIn("s.lastDust = math.max(0, finiteNumber(saved.lastDust, s.lastDust))", src, path)
            self.assertNotIn("math.floor(tonumber(saved.breaks) or 0)", src, path)

    def test_restore_still_returns_blank_state_for_bad_save(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn('if type(saved) ~= "table" then', src, path)
            self.assertIn("return s", src, path)


if __name__ == "__main__":
    unittest.main()
