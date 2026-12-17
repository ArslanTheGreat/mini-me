"""Pass 6 round 5: MineLifeClient.toolOnCharacter requires a Handle BasePart."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round05Test(unittest.TestCase):
    def test_tool_on_character_requires_handle(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function toolOnCharacter(): Instance?"):code.index("local function reachNow(): number")]
        self.assertIn('local handle = child:FindFirstChild("Handle")', fn)
        self.assertIn('if handle and handle:IsA("BasePart") then', fn)
        self.assertLess(fn.index('local handle = child:FindFirstChild("Handle")'), fn.index("return child"))


if __name__ == "__main__":
    unittest.main()
