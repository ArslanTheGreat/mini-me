"""Pass 46 round 5: PickaxeSwing.holdTime refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function holdTime(character): number?"):code.index("local camShakeToken = {}")]
        guard = 'if typeof(character) ~= "Instance" then'
        read = "local player = Players:GetPlayerFromCharacter(character)"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return nil", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
