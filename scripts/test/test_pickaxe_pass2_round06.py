"""Pass 2 round 6: pickaxe-in-hand checks require a real BasePart Handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass2Round06Test(unittest.TestCase):
    def test_handle_must_be_basepart(self) -> None:
        pm = strip_comments((SRC / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = pm[pm.index("local function pickaxeInHand(player: Player): Tool?"):pm.index("local function toolOf(player: Player)")]
        self.assertIn('local handle = child:FindFirstChild("Handle")', fn)
        self.assertIn('if handle and handle:IsA("BasePart") then', fn)
        ml = strip_comments((SRC / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        fn = ml[ml.index("local function pickaxeInHand(player: Player): boolean"):ml.index("local swingWired = nil")]
        self.assertIn('local handle = child:FindFirstChild("Handle")', fn)
        self.assertIn('if handle and handle:IsA("BasePart") then', fn)
        sw = strip_comments((SRC / "shared" / "PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = sw[sw.index("local function toolOf(character)"):sw.index("local function shakeOn(character)")]
        self.assertIn('local handle = child:FindFirstChild("Handle")', fn)
        self.assertIn('if handle and handle:IsA("BasePart") then', fn)
        self.assertIn("return child, handle", fn)


if __name__ == "__main__":
    unittest.main()
