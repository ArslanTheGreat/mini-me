"""Pass 51 round 04: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeIK.luau").read_text(encoding="utf-8"))
        start = code.index("function PickaxeIK.clear(character)")
        end = code.index("return PickaxeIK")
        fn = code[start:end]
        guard = 'if type(PickaxeIK.TARGET_NAME) ~= "string" then'
        reset = 'PickaxeIK.TARGET_NAME = "HG_IKTarget"'
        read = "local target = root and root:FindFirstChild(PickaxeIK.TARGET_NAME)"
        for s in (guard, reset, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(reset, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
