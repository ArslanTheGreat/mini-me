"""Pass 4 round 14: PhysicalMining fills missing remotes in an existing MineLifeRemotes folder."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round14Test(unittest.TestCase):
    def test_mining_remotes_fill_missing(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        self.assertIn('local REMOTE_NAMES = { "Swing", "Impact", "Pickup", "CorePop" }', code)
        self.assertIn("local function ensureRemotes(folder: Folder)", code)
        fn = code[code.index("local function ensureRemotes(folder: Folder)"):code.index("local function miningRemotes(): Folder?")]
        self.assertIn("for _, name in ipairs(REMOTE_NAMES) do", fn)
        self.assertIn("if not folder:FindFirstChild(name) then", fn)
        self.assertIn('local ev = Instance.new("RemoteEvent")', fn)
        mr = code[code.index("local function miningRemotes(): Folder?"):code.index("local function bindSwing()")]
        self.assertIn("ensureRemotes(folder)", mr)
        self.assertIn("ensureRemotes(made)", mr)


if __name__ == "__main__":
    unittest.main()
