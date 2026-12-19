"""Pass 52 round 08: PickaxeSwing.fireImpact guards numeric and string impact fields before format."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function fireImpact(character, state)"):code.index("function PickaxeSwing.release")]
        frame = 'if type(state.contactFrame) ~= "number" or state.contactFrame ~= state.contactFrame or math.abs(state.contactFrame) == math.huge then'
        stage = 'if type(state.swingStage) ~= "number" or state.swingStage ~= state.swingStage or math.abs(state.swingStage) == math.huge then'
        name = 'if state.swingName ~= nil and type(state.swingName) ~= "string" then'
        kind = 'if state.kind ~= nil and type(state.kind) ~= "string" then'
        fmt = 'print(string.format("[Swing] contact: stage %d %s frame %d at %.4f s (%s)",'
        for s in (frame, stage, name, kind, fmt):
            self.assertIn(s, fn)
        for s in (frame, stage, name, kind):
            self.assertLess(fn.index(s), fn.index(fmt))
        self.assertIn("local contactFrame = state.contactFrame or PickaxeClip.CONTACT_FRAME", fn)
        self.assertIn("local swingName = state.swingName or state.kind or \"swing\"", fn)


if __name__ == "__main__":
    unittest.main()
