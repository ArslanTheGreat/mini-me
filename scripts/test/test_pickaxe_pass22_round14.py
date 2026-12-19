"""Pass 22 round 14: PickaxeJuiceClient.slash validates the fallback root look vector."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function slash(at: Vector3, colour: Color3)'):code.index('local center = at - look * 0.45')]
        pos = 0
        at = sl.find('local root = character and character:FindFirstChild("HumanoidRootPart")', pos)
        self.assertNotEqual(-1, at, 'local root = character and character:FindFirstChild("HumanoidRootPart")')
        pos = at + 1
        at = sl.find('look = if root then root.CFrame.LookVector else Vector3.new(0, 0, -1)', pos)
        self.assertNotEqual(-1, at, 'look = if root then root.CFrame.LookVector else Vector3.new(0, 0, -1)')
        pos = at + 1
        at = sl.find('look = Vector3.new(0, 0, -1)', pos)
        self.assertNotEqual(-1, at, 'look = Vector3.new(0, 0, -1)')
        pos = at + 1
        self.assertEqual(2, sl.count('typeof(look) ~= "Vector3" or look.X ~= look.X'))

if __name__ == "__main__":
    unittest.main()
