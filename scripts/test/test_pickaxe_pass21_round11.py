"""Pass 21 round 11: PickaxeJuiceClient.ensurePool sanitizes the pooled slash arc Size."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round11Test(unittest.TestCase):
    def test_pool_slash_size_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensurePool()"):code.index("local function close(list)")]
        length = "local poolSlashLength = math.max(0.05, finiteNumber(CONFIG.slashLength, 0.74))"
        thick = "local poolSlashThickness = math.max(0.01, finiteNumber(CONFIG.slashThickness, 0.16))"
        depth = "local poolSlashDepth = math.max(0.01, finiteNumber(CONFIG.slashDepth, 0.12))"
        write = "arc.Size = Vector3.new(poolSlashLength, poolSlashThickness, poolSlashDepth)"
        for line in (length, thick, depth, write):
            self.assertIn(line, fn)
        self.assertLess(fn.index(length), fn.index(thick))
        self.assertLess(fn.index(thick), fn.index(depth))
        self.assertLess(fn.index(depth), fn.index(write))
        self.assertNotIn("arc.Size = Vector3.new(CONFIG.slashLength", fn)

if __name__ == "__main__":
    unittest.main()
