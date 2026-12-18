"""Pass 32 round 07: PickaxeJuiceClient.ensurePool refuses a non-number flashSize before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensurePool()"):code.index("local function close(list)")]
        guard = 'if type(CONFIG.flashSize) ~= "number" and type(CONFIG.flashSize) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("CONFIG.flashSize = nil", fn)
        read = "local poolFlashSize = tonumber(CONFIG.flashSize) or 1.6"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
