"""Pass 20 round 8: MineLife.startRemotes replaces a non-Folder MineLifeRemotes child."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round08Test(unittest.TestCase):
    def test_start_remotes_replaces_non_folder(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function startRemotes()"):code.index("swing.OnServerEvent:Connect")]
        guard = 'if remotes and not remotes:IsA("Folder") then'
        make = "if not remotes then"
        for line in (guard, "remotes:Destroy()", "remotes = nil", make):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(make))
        block = fn[fn.index(guard):fn.index(make)]
        self.assertIn("remotes:Destroy()", block)
        self.assertIn("remotes = nil", block)


if __name__ == "__main__":
    unittest.main()
