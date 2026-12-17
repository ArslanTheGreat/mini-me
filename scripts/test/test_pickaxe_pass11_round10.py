"""Pass 11 round 10: MineLifeClient.swingGap rejects an infinite tool Cooldown."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round10Test(unittest.TestCase):
    def test_swing_gap_rejects_infinite_tool_cooldown(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function swingGap(): number"):code.index("local function swing()")]
        self.assertIn('local fromTool = tool and tool:GetAttribute("Cooldown")', fn)
        self.assertIn("if fromTool == math.huge or fromTool == -math.huge then", fn)
        self.assertIn("fromTool = nil", fn)
        self.assertLess(fn.index("local fromTool = tool and tool:GetAttribute(\"Cooldown\")"), fn.index("if fromTool == math.huge or fromTool == -math.huge then"))
        self.assertLess(fn.index("if fromTool == math.huge or fromTool == -math.huge then"), fn.index("if type(fromTool) == \"number\" and fromTool > 0 then"))


if __name__ == "__main__":
    unittest.main()
