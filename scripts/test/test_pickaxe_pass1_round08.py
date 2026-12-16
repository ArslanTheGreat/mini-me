"""Pass 1 round 8: PickaxeClient uses Pickaxe.fit so grip frames refresh with the handle size."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PICK = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round08Test(unittest.TestCase):
    def test_client_fit_delegates_to_pickaxe_fit(self) -> None:
        code = strip_comments(PICK.read_text(encoding="utf-8"))
        self.assertIn('local Pickaxe = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Pickaxe"))', code)
        fit = code[code.index("local function fit(tool)"):code.index("local KNOWN =")]
        self.assertIn("local after = Pickaxe.fit(tool)", fit)
        self.assertNotIn("handle.Size = before * factor", fit)
        self.assertIn("local function fit(tool)", code)


if __name__ == "__main__":
    unittest.main()
