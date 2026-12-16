"""Pass 2 round 19: PickaxeJuice.trailWindow uses the clip follow window instead of a stale offset."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeJuice.luau"


class PickaxePass2Round19Test(unittest.TestCase):
    def test_trail_window_reads_follow_frame(self) -> None:
        code = JUICE.read_text(encoding="utf-8")
        block = code[code.index("function PickaxeJuice.trailWindow(): (number, number)"):code.index("-- the pitch of one hit")]
        self.assertIn("local first, last = PickaxeJuice.windowFrames()", block)
        self.assertIn("return first / fps, last / fps", block)
        self.assertNotIn("CONTACT_TIME + PickaxeJuice.TRAIL_AFTER_CONTACT", block)
        self.assertNotIn("TRAIL_AFTER_CONTACT", code)


if __name__ == "__main__":
    unittest.main()
