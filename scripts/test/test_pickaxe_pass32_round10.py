"""Pass 32 round 10: PickaxeJuiceClient.sparks refuses a non-number sparkCount before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function sparks(at: Vector3, colour: Color3)"):code.index("local function impactFrameFlash()")]
        guard = 'if type(CONFIG.sparkCount) ~= "number" and type(CONFIG.sparkCount) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("CONFIG.sparkCount = nil", fn)
        read = "local count = tonumber(CONFIG.sparkCount) or 12"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
