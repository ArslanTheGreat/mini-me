"""Pass 34 round 10: PickaxeJuiceClient.chips refuses non-number chipSeconds"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round10Test(unittest.TestCase):
    def test_round_10_chips_seconds(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function chips(at: Vector3, colour: Color3)"):code.index("local hitSoundRoot = nil")]
        guard = 'if type(CONFIG.chipSeconds) ~= "number" and type(CONFIG.chipSeconds) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("CONFIG.chipSeconds = nil", fn)
        read = "local chipSeconds = tonumber(CONFIG.chipSeconds) or 0.5"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
