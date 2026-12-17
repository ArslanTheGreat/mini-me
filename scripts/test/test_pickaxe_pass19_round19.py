"""Pass 19 round 19: MineLifeClient.ensureCorePool reuses existing HG_CoreFlash parts in HG_CorePool."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round19Test(unittest.TestCase):
    def test_core_pool_reuses_existing_flashes(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensureCorePool()"):code.index("local function clearCoreFlashes()")]
        for line in (
            "local existing = {}",
            "for _, child in ipairs(folder:GetChildren()) do",
            "if child.Name == \"HG_CoreFlash\" and child:IsA(\"BasePart\") then",
            "local flash = existing[i]",
            "if not flash then",
            "flash = Instance.new(\"Part\")",
            "for i = CORE_SLOTS + 1, #existing do",
            "existing[i]:Destroy()",
        ):
            self.assertIn(line, fn)
        self.assertLess(fn.index("local existing = {}"), fn.index("local made = { folder = folder, slots = {} }"))
        self.assertLess(fn.index("local flash = existing[i]"), fn.index("if not flash then"))
        self.assertLess(fn.index("if not flash then"), fn.index("flash = Instance.new(\"Part\")"))


if __name__ == "__main__":
    unittest.main()
