"""Pass 11 round 20: PhysicalMining.toolOf rejects a NaN or infinite saved pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round20Test(unittest.TestCase):
    def test_tool_of_sanitizes_saved_pick(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function toolOf(player: Player)"):code.index("local function voiceHost(seam: Instance?): Instance?")]
        self.assertIn("if type(pick) ~= \"number\" then", fn)
        self.assertIn("if not (pick >= 1) or pick == math.huge then", fn)
        self.assertIn("pick = 1", fn)
        self.assertLess(fn.index("if not (pick >= 1) or pick == math.huge then"), fn.index("local index = math.clamp(math.floor(pick), 1, #TOOL)"))


if __name__ == "__main__":
    unittest.main()
