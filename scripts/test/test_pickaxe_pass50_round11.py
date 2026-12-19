"""Pass 50 round 11: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass50Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        start = code.index("local function tierNow")
        end = code.index("\nend", start)
        fn = code[start:end]
        guard = 'if type(PickaxeTiers.MAX_TIER) ~= "number" or PickaxeTiers.MAX_TIER ~= PickaxeTiers.MAX_TIER or PickaxeTiers.MAX_TIER < 1 or PickaxeTiers.MAX_TIER == math.huge then'
        body = 'PickaxeTiers.MAX_TIER = 8'
        read = 'return math.clamp(math.floor(t), 1, PickaxeTiers.MAX_TIER)'
        for s in (guard, body, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(body, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
