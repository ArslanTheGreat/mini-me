"""Pass 32 round 08: PickaxeJuiceClient.slash refuses a non-number slashSeconds before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round08Test(unittest.TestCase):
    def test_round_08_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function slash(at: Vector3, colour: Color3)"):code.index("local function sparks(at: Vector3, colour: Color3)")]
        guard = 'if type(CONFIG.slashSeconds) ~= "number" and type(CONFIG.slashSeconds) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("CONFIG.slashSeconds = nil", fn)
        read = "local seconds = tonumber(CONFIG.slashSeconds) or 1.0"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
