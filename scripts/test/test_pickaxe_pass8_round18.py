"""Pass 8 round 18: GirlUltimate forcing MineStr near the break also updates Stage and DamageStage."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass8Round18Test(unittest.TestCase):
    def test_ultimate_updates_seam_stage(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlUltimate.luau").read_text(encoding="utf-8"))
        helper = code[code.index("local function forceSeamMineStr(seam, needed)"):code.index("local ROOT_KINDS")]
        body = code[code.index("local seams = seamsNear(origin, row.radius)"):code.index("workspace:SetAttribute(\"HG_UltLast\", string.format(\"%s: %s, %d seam(s)\"")]
        self.assertIn("seam:SetAttribute(\"Stage\", stage)", helper)
        self.assertIn("seam:SetAttribute(\"DamageStage\", stage)", helper)
        self.assertIn("seam:SetAttribute(\"StageName\"", helper)
        self.assertGreaterEqual(body.count("forceSeamMineStr(seam, needed)"), 2)
        self.assertNotIn("seam:SetAttribute(\"MineStr\", needed)", body)


if __name__ == "__main__":
    unittest.main()
