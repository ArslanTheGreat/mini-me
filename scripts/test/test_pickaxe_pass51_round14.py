"""Pass 51 round 14: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Tools.luau").read_text(encoding="utf-8"))
        start = code.index("local function trisOf(spec)")
        end = code.index("local PALETTE = {")
        fn = code[start:end]
        guard = 'if type(spec) ~= "table" then'
        reset = "return TRIS_PER_PART"
        read = "if spec and spec.shape == Enum.PartType.Cylinder then"
        for s in (guard, reset, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(reset, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
