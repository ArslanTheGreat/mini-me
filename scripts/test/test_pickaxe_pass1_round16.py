"""Pass 1 round 16: Pickaxe.ungrip requires the matching pickaxe handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PICK = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Pickaxe.luau"


class PickaxePass1Round16Test(unittest.TestCase):
    def test_ungrip_only_destroys_matching_handle_joint(self) -> None:
        raw = PICK.read_text(encoding="utf-8")
        ungrip = raw[raw.index("function Pickaxe.ungrip(tool, character)"):raw.index("-- Size by measurement")]
        self.assertNotIn("(not handle or joint.Part1 == handle)", ungrip)
        self.assertIn("handle and joint.Part1 == handle", ungrip)
        self.assertIn("joint:Destroy()", ungrip)


if __name__ == "__main__":
    unittest.main()
