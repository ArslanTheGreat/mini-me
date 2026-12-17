"""Pass 6 round 7: MineLifeClient.CharacterRemoving resets the swing pattern and stops the loop."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round07Test(unittest.TestCase):
    def test_character_removing_resets_pattern(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        removed = code[code.index("player.CharacterRemoving:Connect(function()"):]
        self.assertIn("PickaxeClip.patternReset(pattern)", removed)
        self.assertIn("stopPatternLoop()", removed)
        self.assertIn('publishPattern(0, "idle", false)', removed)
        self.assertIn("nextSwingAt = 0", removed)


if __name__ == "__main__":
    unittest.main()
