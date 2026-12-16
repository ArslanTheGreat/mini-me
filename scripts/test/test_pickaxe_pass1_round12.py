"""Pass 1 round 12: release clears the stale R6 pose attributes."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SWING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round12Test(unittest.TestCase):
    def test_release_clears_pose_attributes(self) -> None:
        code = strip_comments(SWING.read_text(encoding="utf-8"))
        release = code[code.index("function PickaxeSwing.release(character)"):code.index("function PickaxeSwing.attach(tool, character)")]
        for attr in ("HG_SwingFrameNow", "HG_SwingPitch", "HG_SwingRoll", "HG_SwingRootPitch"):
            self.assertIn(f'character:SetAttribute("{attr}", nil)', release)
        self.assertLess(release.index('character:SetAttribute("HG_SwingFrameNow", nil)'), release.index("if state then"))


if __name__ == "__main__":
    unittest.main()
