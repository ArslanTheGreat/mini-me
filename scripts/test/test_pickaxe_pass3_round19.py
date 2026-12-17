"""Pass 3 round 19: server hit and break sounds use a BasePart host instead of the seam Model."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round19Test(unittest.TestCase):
    def test_sounds_use_basepart_host(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        self.assertIn("local function voiceHost(seam: Instance?): Instance?", code)
        host = code[code.index("local function voiceHost"):code.index("local function sound(parent: Instance")]
        self.assertIn('if seam and seam:IsA("Model") then', host)
        self.assertIn("local primary = seam.PrimaryPart", host)
        self.assertIn('if primary and primary:IsA("BasePart") then', host)
        self.assertIn('seam:FindFirstChildWhichIsA("BasePart", true)', host)
        sound = code[code.index("local function sound(parent: Instance"):code.index("local CHIP_SLOTS = 15")]
        self.assertIn("s.Parent = voiceHost(parent) or parent", sound)
        self.assertNotIn("s.Parent = parent", sound)
        brk = code[code.index("local function breakSound(seam: Model, tier: string)"):code.index("local function loseShard(seam: Model)")]
        self.assertIn("s.Parent = voiceHost(seam) or seam", brk)
        self.assertNotIn("s.Parent = seam", brk)


if __name__ == "__main__":
    unittest.main()
