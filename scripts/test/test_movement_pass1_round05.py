"""Movement audit pass 1 round 5: detach clears cached locomotion tracks.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MovePoseRunner.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round05Test(unittest.TestCase):
    def test_detach_clears_cached_tracks(self) -> None:
        code = strip_comments(RUNNER.read_text(encoding="utf-8"))
        detach = code[code.index("function MovePoseRunner.detach"):code.index("function MovePoseRunner.tick")]
        self.assertIn("MovePoseRunner.clearTracks(character); return true", detach)
        helper = code[code.index("function MovePoseRunner.clearTracks"):code.index("function MovePoseRunner.stepLiftTarget")]
        self.assertIn("MovePoseRunner.TRACKS[character] = nil", helper)
        self.assertIn("for name, track in pairs(tracks) do", helper)
        self.assertIn("MovePoseRunner.kill(character, name, track)", helper)


if __name__ == "__main__":
    unittest.main()
