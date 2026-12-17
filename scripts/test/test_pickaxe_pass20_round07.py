"""Pass 20 round 7: PhysicalMining.miningRemotes replaces a non-Folder MineLifeRemotes child."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round07Test(unittest.TestCase):
    def test_mining_remotes_replaces_non_folder(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function miningRemotes(): Folder?"):code.index("local function bindSwing()")]
        guard = 'if folder and not folder:IsA("Folder") then'
        for line in (guard, "folder:Destroy()", "folder = nil", 'if folder then'):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index("if folder then"))
        block = fn[fn.index(guard):fn.index("if folder then")]
        self.assertIn("folder:Destroy()", block)
        self.assertIn("folder = nil", block)


if __name__ == "__main__":
    unittest.main()
