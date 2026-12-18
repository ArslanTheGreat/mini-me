"""Pass 52 round 07: PickaxeSwing.fireImpact guards elapsed and contactTime before math.min."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function fireImpact(character, state)"):code.index("function PickaxeSwing.release")]
        elapsed = 'if type(state.elapsed) ~= "number" or state.elapsed ~= state.elapsed or math.abs(state.elapsed) == math.huge then'
        contact = 'if type(state.contactTime) ~= "number" or state.contactTime ~= state.contactTime or state.contactTime < 0 or math.abs(state.contactTime) == math.huge then'
        use = "local impactAt = math.min(state.elapsed, contactAt)"
        for s in (elapsed, contact, use):
            self.assertIn(s, fn)
        self.assertLess(fn.index(elapsed), fn.index(use))
        self.assertLess(fn.index(contact), fn.index(use))


if __name__ == "__main__":
    unittest.main()
