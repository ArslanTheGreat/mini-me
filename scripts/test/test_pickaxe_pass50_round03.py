"""Pass 50 round 03: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass50Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        start = code.index("local function clearLook")
        end = code.index("\nend", start)
        fn = code[start:end]
        guard = 'if type(CONFIG) ~= "table" then'
        body = 'CONFIG = {}'
        read = 'CONFIG.slashLength = math.max(0.05, finiteNumber(CONFIG.slashLength, 0.74))'
        for s in (guard, body, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(body, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
