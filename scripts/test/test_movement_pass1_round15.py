"""Movement audit pass 1 round 15: FootIK only plants on collidable ground.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FOOT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "FootIK.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round15Test(unittest.TestCase):
    def test_foot_ray_respects_collision(self) -> None:
        code = strip_comments(FOOT.read_text(encoding="utf-8"))
        step = code[code.index("function FootIK.step"):code.index("function FootIK.start")]
        self.assertIn("params.IgnoreWater = true", step)
        self.assertIn("params.RespectCanCollide = true", step)


if __name__ == "__main__":
    unittest.main()
