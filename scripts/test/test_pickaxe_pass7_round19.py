"""Pass 7 round 19: MineLifeClient.publishPattern clears the stale PickaxeSwing attributes on idle."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round19Test(unittest.TestCase):
    def test_publish_pattern_clears_swing_stage(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        publish = code[code.index("local function publishPattern("):code.index('print("[Swing] pattern: "')]
        else_branch = publish[publish.index("\t\telse\n"):]
        for key in ("HG_SwingStage", "HG_ComboFollowTime", "HG_SwingFrames", "HG_SwingHoldFrames", "HG_SwingStageFrames", "HG_SwingStartWall"):
            self.assertIn(f'target:SetAttribute("{key}", nil)', else_branch, key)


if __name__ == "__main__":
    unittest.main()
