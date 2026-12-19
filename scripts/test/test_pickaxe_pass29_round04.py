"""Pass 29 round 4: PickaxeTiers.forPick refuses a non-number, non-string pick level."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round04Test(unittest.TestCase):
    def test_round_04_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeTiers.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeTiers.forPick(pick): any"):code.index("function PickaxeTiers.byKey(key)")]
        guard = 'if type(pick) ~= "number" and type(pick) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local n = tonumber(pick) or 1"))
        self.assertIn("pick = 1", fn[fn.index(guard):fn.index("local n = tonumber(pick) or 1")])


if __name__ == "__main__":
    unittest.main()
