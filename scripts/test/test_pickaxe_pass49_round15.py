"""Pass 49 round 15: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function showBanner(text: string)"):code.index("local function rememberCore(inst)", code.index("local function showBanner(text: string)"))]
        guard = 'if type(text) ~= "string" then'
        read = 'if bannerBusy then'
        self.assertIn(guard, fn)
        self.assertIn('return', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
