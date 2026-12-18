"""Map audit pass 26 round 8: MineAir loop reads Position on non-BasePart host or root (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round8(unittest.TestCase):
    def test_loop_basepart_guard(self) -> None:
        for raw in pair("MineAir"):
            block = raw[raw.index("RunService.Heartbeat:Connect"):raw.index("function MineAir.start")]
            self.assertIn('local eye = if root and root:IsA("BasePart") then root.Position else nil', block)
            self.assertIn('if not host or not host:IsA("BasePart") then', block)
            self.assertNotIn("(host :: BasePart).Position - eye", block)

if __name__ == "__main__":
    unittest.main()
