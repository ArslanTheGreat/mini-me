"""Pass 12 round 12: PickaxeCarry.step sanitizes a corrupted blend weight."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round12Test(unittest.TestCase):
    def test_step_sanitizes_corrupted_weight(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.step"):code.index("local bound = false")]
        self.assertIn("if type(st.weight) ~= \"number\" or st.weight ~= st.weight or st.weight == math.huge or st.weight == -math.huge then", fn)
        self.assertIn("st.weight = 0", fn)
        self.assertIn("elseif st.weight > 1 then", fn)
        self.assertIn("st.weight = 1", fn)
        self.assertLess(fn.index("if type(st.weight) ~= \"number\""), fn.index("if target > st.weight then"))


if __name__ == "__main__":
    unittest.main()
