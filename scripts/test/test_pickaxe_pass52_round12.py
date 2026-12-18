"""Pass 52 round 12: PickaxeJuiceClient.seamNear skips a non-table seam or non-Vector3 point."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function seamNear(at: Vector3)"):code.index("local function criticalColour")]
        entry = 'if type(entry) ~= "table" then'
        point = 'if typeof(entry.point) ~= "Vector3" then'
        spent = "if not entry.spent then"
        dist = "local distance = (entry.point - at).Magnitude"
        for s in (entry, point, spent, dist):
            self.assertIn(s, fn)
        self.assertLess(fn.index(entry), fn.index(spent))
        self.assertLess(fn.index(point), fn.index(spent))
        self.assertLess(fn.index(spent), fn.index(dist))


if __name__ == "__main__":
    unittest.main()
