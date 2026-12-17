"""World pass 3 round 8: Guidance BETA must preserve partial quest awards like map."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class GuidanceAwardPartialTest(unittest.TestCase):
    def test_partial_award_state_is_restored_and_published(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("local awardPartial = {}", src, path)
            self.assertIn("awardPartial = awardPartial,", src, path)
            self.assertIn('if type(saved.awardPartial) == "table" then', src, path)
            self.assertIn("s.awardPartial = {}", src, path)
            self.assertIn("s.awardPartial[i] = { dust = part.dust == true, glimmer = part.glimmer == true }", src, path)

    def test_restore_only_accepts_boolean_award_parts(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn('if type(part) == "table" and (part.dust == true or part.glimmer == true) then', src, path)
            self.assertIn("local i = tonumber(index)", src, path)


if __name__ == "__main__":
    unittest.main()
