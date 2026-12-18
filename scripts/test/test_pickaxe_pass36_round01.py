"""Pass 36 round 1: PickaxeJuiceClient.slash cfgNum refuses non-number config values"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round01Test(unittest.TestCase):
    def test_round_01_slash_cfg_num(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function cfgNum(value, fallback)"):code.index("local slashSpanDeg")]
        guard = 'if type(value) ~= "number" and type(value) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("return fallback", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("local n = tonumber(value)"))


if __name__ == "__main__":
    unittest.main()
