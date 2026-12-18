"""Pass 48 round 11: PhysicalMining.nearestSeam refuses a non-table folder list."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function nearestSeam(player: Player, dir: Vector3)"):code.index("local function refuse(player: Player, why: string)")]
        guard = 'if type(folders) ~= "table" then'
        read = "local folders = seamFolders()"
        stop = "if #folders == 0 then"
        self.assertIn(guard, fn)
        self.assertIn("folders = {}", fn[fn.index(guard):fn.index(stop)])
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(stop))


if __name__ == "__main__":
    unittest.main()
