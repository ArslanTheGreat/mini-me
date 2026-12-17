"""Pass 5 round 15: PhysicalMining.ensureRemotes replaces a same-named non-RemoteEvent child."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round15Test(unittest.TestCase):
    def test_remotes_replace_wrong_class(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensureRemotes(folder: Folder)"):code.index("local function miningRemotes(): Folder?")]
        self.assertIn("if not folder:FindFirstChild(name) then", fn)
        self.assertIn("else", fn)
        self.assertIn("local existing = folder:FindFirstChild(name)", fn)
        self.assertIn('if not existing:IsA("RemoteEvent") then', fn)
        self.assertIn("existing:Destroy()", fn)


if __name__ == "__main__":
    unittest.main()
