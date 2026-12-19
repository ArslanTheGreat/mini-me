"""Pass 32 round 09: PickaxeJuiceClient.slash refuses a non-number nextSlash before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function slash(at: Vector3, colour: Color3)"):code.index("local function sparks(at: Vector3, colour: Color3)")]
        guard = 'if type(state.nextSlash) ~= "number" and type(state.nextSlash) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("state.nextSlash = 0", fn)
        read = "local rawNext = tonumber(state.nextSlash)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
