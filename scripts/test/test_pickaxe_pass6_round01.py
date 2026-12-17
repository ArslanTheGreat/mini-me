"""Pass 6 round 1: MineLife.startRemotes replaces non-RemoteEvent remote children."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round01Test(unittest.TestCase):
    def test_start_remotes_replaces_wrong_class(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function startRemotes()"):code.index("swing.OnServerEvent:Connect")]
        self.assertIn('if swing and not swing:IsA("RemoteEvent") then', fn)
        self.assertIn("swing:Destroy()", fn)
        self.assertIn('if existing and not existing:IsA("RemoteEvent") then', fn)
        self.assertIn("existing:Destroy()", fn)
        self.assertLess(fn.index('if swing and not swing:IsA("RemoteEvent") then'), fn.index("if swing == swingWired then"))


if __name__ == "__main__":
    unittest.main()
