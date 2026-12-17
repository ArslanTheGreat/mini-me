"""Pass 6 round 8: MineLifeClient.bindMineRemotes ignores a non-Folder remotes child."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round08Test(unittest.TestCase):
    def test_mine_remotes_require_folder(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindMineRemotes(folder)"):code.index("bindMineRemotes(remotes)")]
        self.assertIn('if folder and not folder:IsA("Folder") then', fn)
        self.assertLess(fn.index('if folder and not folder:IsA("Folder") then'), fn.index("if not folder or folder == boundRemotesFolder then"))


if __name__ == "__main__":
    unittest.main()
