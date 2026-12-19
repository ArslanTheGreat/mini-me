"""Pass 49 round 08: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function fxFolder(): Folder"):code.index("local PARK = CFrame.new(0, -500, 0)", code.index("local function fxFolder(): Folder"))]
        guard = 'if folder and not folder:IsA("Folder") then'
        read = 'if not folder then'
        self.assertIn(guard, fn)
        self.assertIn('folder = nil', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
