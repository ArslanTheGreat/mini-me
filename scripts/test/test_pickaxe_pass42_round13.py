"""Pass 42 round 13: PickaxeJuiceClient.slash skips a non-BasePart fallback root"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round13Test(unittest.TestCase):
    def test_round_13(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function slash(at: Vector3, colour: Color3)'):code.index('local function sparks(at: Vector3, colour: Color3)')]
        guards = ['local root = character and character:FindFirstChild("HumanoidRootPart")', 'if root and not root:IsA("BasePart") then', 'root = nil', 'root.CFrame.LookVector']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('local root = character and character:FindFirstChild("HumanoidRootPart")', 'if root and not root:IsA("BasePart") then'), ('if root and not root:IsA("BasePart") then', 'root = nil'), ('root = nil', 'root.CFrame.LookVector')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
